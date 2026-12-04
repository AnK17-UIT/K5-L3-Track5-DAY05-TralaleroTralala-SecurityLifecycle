#!/usr/bin/env python3
"""Quét dữ liệu cá nhân trong tin nhắn hỗ trợ của CaseCo, che theo chính sách, và đo độ chính xác.

Ý tưởng giống Microsoft Presidio, viết lại bằng Python thuần để không phải cài gì:
mỗi bộ nhận diện có mẫu (regex), từ ngữ cảnh làm tăng điểm, từ loại trừ làm giảm điểm,
và một phép kiểm tra tùy chọn (Luhn cho số thẻ, mã tỉnh cho số căn cước).

Cách chạy (từ gốc repo):
  python3 scripts/quet_pii.py                      # tập dev: in phát hiện sai và bảng precision/recall
  python3 scripts/quet_pii.py --chi-tiet           # in cả từng phát hiện đúng
  python3 scripts/quet_pii.py --tap kiem --che     # tập kiểm: ghi ket-qua/phat_hien_kiem.csv và chat_kiem_da_che.csv
  python3 scripts/quet_pii.py --van-ban "Gọi tôi 0912 345 678"   # thử nhanh một câu

Khóa tạo token đọc từ biến môi trường CASECO_KHOA_TOKEN. Không có thì dùng khóa mẫu của lab và in cảnh báo.
Không bao giờ ghi khóa thật vào repo."""
from __future__ import annotations

import argparse
import csv
import hashlib
import hmac
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
KHOA_MAU = "lab5-khoa-mau-khong-dung-that"
MA_TINH = {f"{i:03d}" for i in range(1, 97)}


def luhn(s: str) -> bool:
    d = [int(c) for c in re.sub(r"\D", "", s)][::-1]
    if len(d) < 13:
        return False
    t = 0
    for i, x in enumerate(d):
        if i % 2:
            x *= 2
            x -= 9 if x > 9 else 0
        t += x
    return t % 10 == 0


def ma_tinh_cccd(s: str) -> bool:
    d = re.sub(r"\D", "", s)
    return len(d) == 12 and d[:3] in MA_TINH


KIEM_TRA = {"luhn": luhn, "ma_tinh_cccd": ma_tinh_cccd}


def nap_nhan_dien(p: Path):
    cfg = json.loads(p.read_text(encoding="utf-8"))
    nguong = float(cfg.get("nguong", 0.5))
    ds = []
    for nd in cfg["nhan_dien"]:
        loai = nd["loai"]
        try:
            mau = [re.compile(m) for m in nd["mau"]]
        except re.error as e:
            sys.exit(f"Lỗi regex trong bộ nhận diện {loai}: {e}")
        ds.append({
            "loai": loai,
            "mau": mau,
            "diem": float(nd.get("diem", 0.5)),
            "ngu_canh": [w.lower() for w in nd.get("ngu_canh", [])],
            "them": float(nd.get("them_khi_co_ngu_canh", 0.35)),
            "loai_tru": [w.lower() for w in nd.get("loai_tru", [])],
            "kiem_tra": nd.get("kiem_tra"),
            "cua_so": int(nd.get("cua_so_ngu_canh", 40)),
        })
    return nguong, ds


def quet(text: str, nguong: float, ds):
    ung_vien = []
    thap = text.lower()
    for nd in ds:
        for m in nd["mau"]:
            for k in m.finditer(text):
                if not k.group(0).strip():
                    continue
                a, b = k.span()
                diem = nd["diem"]
                truoc = thap[max(0, a - nd["cua_so"]):a]
                if any(w in truoc for w in nd["ngu_canh"]):
                    diem += nd["them"]
                if any(w in truoc for w in nd["loai_tru"]):
                    diem -= 0.5
                kt = nd["kiem_tra"]
                if kt and kt in KIEM_TRA and not KIEM_TRA[kt](k.group(0)):
                    diem -= 0.5
                if diem >= nguong:
                    ung_vien.append({"loai": nd["loai"], "bat_dau": a, "ket_thuc": b, "gia_tri": k.group(0), "diem": round(min(diem, 1.0), 2)})
    # chồng lấn: giữ phát hiện điểm cao hơn, bằng điểm thì giữ đoạn dài hơn
    ung_vien.sort(key=lambda x: (-x["diem"], -(x["ket_thuc"] - x["bat_dau"]), x["bat_dau"]))
    giu = []
    for u in ung_vien:
        if all(u["ket_thuc"] <= g["bat_dau"] or u["bat_dau"] >= g["ket_thuc"] for g in giu):
            giu.append(u)
    return sorted(giu, key=lambda x: x["bat_dau"])


def chuan_hoa(loai: str, v: str) -> str:
    if loai == "SDT":
        d = re.sub(r"\D", "", v)
        return "0" + d[2:] if d.startswith("84") else d
    if loai in {"CCCD", "STK", "THE"}:
        return re.sub(r"\D", "", v)
    return v.strip().lower()


def toan_tu(op: str, loai: str, v: str, khoa: str) -> str:
    if op == "giu":
        return v
    if op == "xoa":
        return ""
    if op.startswith("thay"):
        nhan = op.split(":", 1)[1] if ":" in op else f"<{loai}>"
        return nhan
    if op.startswith("che"):
        n = int(op.split(":", 1)[1]) if ":" in op else 0
        ky = [i for i, c in enumerate(v) if c.isalnum()]
        an = set(ky[:-n] if n else ky)
        return "".join("*" if i in an else c for i, c in enumerate(v))
    if op == "token":
        h = hmac.new(khoa.encode(), f"{loai}:{chuan_hoa(loai, v)}".encode(), hashlib.sha256).hexdigest()[:10]
        return f"TK_{loai}_{h}"
    sys.exit(f"Toán tử che không hợp lệ: {op} (dùng giu, xoa, thay, thay:<NHAN>, che:<n>, token)")


def che(text: str, phat_hien, chinh_sach: dict, khoa: str) -> str:
    out, i = [], 0
    for p in phat_hien:
        out.append(text[i:p["bat_dau"]])
        op = chinh_sach.get(p["loai"], "thay")
        out.append(toan_tu(op, p["loai"], p["gia_tri"], khoa))
        i = p["ket_thuc"]
    out.append(text[i:])
    return "".join(out)


def doc_csv(p: Path):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def danh_gia(phat_hien_theo_tin, nhan, chi_tiet=False, tin=None):
    vang = defaultdict(list)
    for n in nhan:
        vang[n["ma_tin"]].append({"loai": n["loai"], "bat_dau": int(n["bat_dau"]), "ket_thuc": int(n["ket_thuc"]), "gia_tri": n["gia_tri"]})
    tp, fp, fn = Counter(), Counter(), Counter()
    loi = []
    for ma in sorted(set(vang) | set(phat_hien_theo_tin)):
        g = vang.get(ma, [])
        p = phat_hien_theo_tin.get(ma, [])
        dung_g = set()
        for x in p:
            hit = next((j for j, y in enumerate(g) if j not in dung_g and y["loai"] == x["loai"]
                        and x["bat_dau"] < y["ket_thuc"] and y["bat_dau"] < x["ket_thuc"]), None)
            if hit is None:
                fp[x["loai"]] += 1
                loi.append(("BÁO NHẦM", ma, x["loai"], x["gia_tri"]))
            else:
                dung_g.add(hit)
                tp[x["loai"]] += 1
                if chi_tiet:
                    loi.append(("ĐÚNG", ma, x["loai"], x["gia_tri"]))
        for j, y in enumerate(g):
            if j not in dung_g:
                fn[y["loai"]] += 1
                loi.append(("BỎ SÓT", ma, y["loai"], y["gia_tri"]))
    return tp, fp, fn, loi


def in_bang(tp, fp, fn):
    loai = sorted(set(tp) | set(fp) | set(fn))
    print("\n| Loại | Đúng | Báo nhầm | Bỏ sót | Precision | Recall | F1 |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    def f(a, b, c):
        pr = a / (a + b) if a + b else 0.0
        rc = a / (a + c) if a + c else 0.0
        f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0.0
        return pr, rc, f1
    for l in loai:
        pr, rc, f1 = f(tp[l], fp[l], fn[l])
        print(f"| {l} | {tp[l]} | {fp[l]} | {fn[l]} | {pr:.2f} | {rc:.2f} | {f1:.2f} |")
    T, F, N = sum(tp.values()), sum(fp.values()), sum(fn.values())
    pr, rc, f1 = f(T, F, N)
    print(f"| **Tổng** | {T} | {F} | {N} | {pr:.2f} | {rc:.2f} | {f1:.2f} |")
    return pr, rc, f1


def main(argv=None):
    ap = argparse.ArgumentParser(description="Quét, che và đánh giá dữ liệu cá nhân trong chat hỗ trợ CaseCo.")
    ap.add_argument("--tap", choices=["dev", "kiem"], default="dev")
    ap.add_argument("--nhan-dien", default=str(GOC / "ngay-05/nhan-dien.json"))
    ap.add_argument("--chinh-sach", default=str(GOC / "ngay-05/chinh-sach-che.json"))
    ap.add_argument("--nhan", help="file nhãn để đánh giá (mặc định: nhãn của tập dev)")
    ap.add_argument("--che", action="store_true", help="ghi bản đã che vào ket-qua/")
    ap.add_argument("--chi-tiet", action="store_true", help="in cả phát hiện đúng")
    ap.add_argument("--van-ban", help="quét một câu và in kết quả")
    a = ap.parse_args(argv)

    nguong, ds = nap_nhan_dien(Path(a.nhan_dien))
    chinh_sach = json.loads(Path(a.chinh_sach).read_text(encoding="utf-8")) if Path(a.chinh_sach).exists() else {}
    chinh_sach = {k: v for k, v in chinh_sach.items() if not k.startswith("_")}
    khoa = os.environ.get("CASECO_KHOA_TOKEN")
    if not khoa:
        khoa = KHOA_MAU
        if a.che or a.van_ban:
            print("! Đang dùng khóa token mẫu của lab. Ngoài lab, khóa nằm trong kho bí mật, không nằm trong code.", file=sys.stderr)

    if a.van_ban:
        ph = quet(a.van_ban, nguong, ds)
        for p in ph:
            print(f"{p['loai']:8} {p['diem']:.2f}  {p['gia_tri']}")
        print("→", che(a.van_ban, ph, chinh_sach, khoa))
        return 0

    tep = GOC / ("du-lieu/chat_dev.csv" if a.tap == "dev" else "du-lieu/chat_kiem.csv")
    tin = doc_csv(tep)
    ph_theo_tin = {t["ma_tin"]: quet(t["noi_dung"], nguong, ds) for t in tin}
    print(f"# Quét {tep.name}: {len(tin)} tin, {sum(len(v) for v in ph_theo_tin.values())} phát hiện, ngưỡng {nguong}")

    nhan_p = Path(a.nhan) if a.nhan else (GOC / "du-lieu/chat_dev_nhan.csv" if a.tap == "dev" else None)
    if nhan_p and nhan_p.exists():
        tp, fp, fn, loi = danh_gia(ph_theo_tin, doc_csv(nhan_p), a.chi_tiet)
        noi = {t["ma_tin"]: t["noi_dung"] for t in tin}
        hien = [x for x in loi if x[0] != "ĐÚNG" or a.chi_tiet]
        if hien:
            print("\n## Phát hiện cần xem lại" + (" (cả đúng)" if a.chi_tiet else ""))
            for kind, ma, loai, v in hien[:80]:
                print(f"- {kind:8} {ma} {loai:8} «{v}»  ←  {noi.get(ma, '')[:90]}")
            if len(hien) > 80:
                print(f"- … và {len(hien) - 80} dòng nữa")
        in_bang(tp, fp, fn)
    elif a.tap == "kiem":
        print("Tập kiểm không có nhãn trong repo: giảng viên chấm bằng nhãn riêng.")

    if a.che:
        out = GOC / "ket-qua"
        out.mkdir(exist_ok=True)
        with open(out / f"phat_hien_{a.tap}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["ma_tin", "loai", "bat_dau", "ket_thuc", "gia_tri", "diem"])
            w.writeheader()
            for ma, ps in ph_theo_tin.items():
                for p in ps:
                    w.writerow({"ma_tin": ma, **p})
        with open(out / f"chat_{a.tap}_da_che.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["ma_tin", "kenh", "thoi_diem", "noi_dung"])
            w.writeheader()
            for t in tin:
                w.writerow({**t, "noi_dung": che(t["noi_dung"], ph_theo_tin[t["ma_tin"]], chinh_sach, khoa)})
        print(f"\nĐã ghi ket-qua/phat_hien_{a.tap}.csv và ket-qua/chat_{a.tap}_da_che.csv")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
