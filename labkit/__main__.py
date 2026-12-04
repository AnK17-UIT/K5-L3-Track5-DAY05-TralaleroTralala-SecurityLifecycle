"""``python3 -m labkit [--checkpoint-1] [ĐƯỜNG_DẪN]``: kiểm hình thức bài Lab 5 trước khi đẩy lên fork.

Chỉ soát hình thức: đủ file, đủ dòng, giá trị hợp lệ, không còn ô "…". Nội dung đúng hay sai do giảng viên chấm."""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

LOP = {"CONG_KHAI", "NOI_BO", "MAT", "HAN_CHE"}
DLCN = {"khong", "co_ban", "nhay_cam"}
QUYEN = {"KHONG", "TONG_HOP", "TOKEN", "CHE", "DAY_DU"}
DIEU_KIEN = {"co_ticket", "trong_ca"}
VAI_TRO = ["tong_dai_vien", "nha_khoa_hoc_du_lieu", "marketing", "van_hanh_tai_xe"]
HANH_DONG = {"XOA", "AN_DANH", "LUU_TRU_LANH"}
CAN_CO = {"EMAIL", "SDT", "CCCD", "BIEN_SO", "STK", "THE"}
CUSTODIAN = re.compile(r"\b(data engineering|it|team data|phòng it|kỹ thuật|ky thuat|dữ liệu kỹ thuật)\b", re.I)
TOAN_TU = re.compile(r"^(giu|xoa|token|thay(:.+)?|che(:\d+)?)$")


class KQ:
    def __init__(self):
        self.loi, self.canh_bao, self.dat = [], [], []

    def ok(self, s): self.dat.append(s)
    def err(self, s): self.loi.append(s)
    def warn(self, s): self.canh_bao.append(s)


def doc(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def kiem_phan_loai(g: Path, k: KQ):
    p = g / "ngay-05/phan-loai-truong.csv"
    can = {(r["bang"], r["cot"]) for r in doc(g / "du-lieu/danh-muc-truong.csv")}
    rows = doc(p)
    co = {(r["bang"].strip(), r["cot"].strip()) for r in rows}
    if can - co:
        k.err(f"phan-loai-truong.csv thiếu {len(can - co)} trường: " + ", ".join(f"{a}.{b}" for a, b in sorted(can - co)[:5]))
    sai = 0
    for r in rows:
        ten = f"{r['bang']}.{r['cot']}"
        lop, dl = r.get("lop", "").strip(), r.get("dlcn", "").strip()
        if lop not in LOP:
            k.err(f"{ten}: lop '{lop}' không thuộc {sorted(LOP)}"); sai += 1; continue
        if dl not in DLCN:
            k.err(f"{ten}: dlcn '{dl}' không thuộc {sorted(DLCN)}"); sai += 1; continue
        if dl != "khong" and not r.get("can_cu", "").strip():
            k.err(f"{ten}: là dữ liệu cá nhân nhưng chưa ghi căn cứ"); sai += 1
        o = r.get("owner", "").strip()
        if not o:
            k.err(f"{ten}: thiếu owner"); sai += 1
        elif CUSTODIAN.search(o):
            k.err(f"{ten}: owner '{o}' là custodian, không phải chức danh nghiệp vụ"); sai += 1
        if dl == "nhay_cam" and lop != "HAN_CHE":
            k.warn(f"{ten}: dữ liệu nhạy cảm nhưng xếp {lop}; ghi rõ lý do trong căn cứ (ví dụ đã giả danh)")
    if not sai and not (can - co):
        k.ok(f"phan-loai-truong.csv: đủ {len(can)} trường, giá trị hợp lệ")


def kiem_nhan_dien(g: Path, k: KQ):
    p = g / "ngay-05/nhan-dien.json"
    try:
        cfg = json.loads(p.read_text(encoding="utf-8"))
        loai = {nd["loai"] for nd in cfg["nhan_dien"]}
        for nd in cfg["nhan_dien"]:
            for m in nd["mau"]:
                re.compile(m)
    except Exception as e:  # noqa: BLE001
        k.err(f"nhan-dien.json không đọc được: {e}"); return set()
    thieu = CAN_CO - loai
    if thieu:
        k.err("nhan-dien.json còn thiếu bộ nhận diện: " + ", ".join(sorted(thieu)))
    else:
        k.ok(f"nhan-dien.json: {len(loai)} loại ({', '.join(sorted(loai))})")
    try:
        run = subprocess.run([sys.executable, "-X", "utf8", str(g / "scripts/quet_pii.py")],
                             cwd=g, capture_output=True, encoding="utf-8", timeout=60)
        if run.returncode:
            k.err(f"scripts/quet_pii.py chạy lỗi (mã {run.returncode}); chạy riêng để xem chi tiết")
            return loai
        tong = [line for line in run.stdout.splitlines() if line.startswith("| **Tổng**")]
        if not tong:
            k.err("scripts/quet_pii.py không in bảng F1 tập dev; chạy riêng để xem chi tiết")
            return loai
        f1 = tong[-1].split("|")[-2].strip()
        k.ok(f"F1 trên tập dev: {f1} (để tham khảo; điểm chấm theo tập kiểm của giảng viên)")
    except Exception as e:  # noqa: BLE001
        k.err(f"không chạy được scripts/quet_pii.py: {e}")
    return loai


def kiem_che(g: Path, k: KQ, loai):
    p = g / "ngay-05/chinh-sach-che.json"
    try:
        cs = {a: b for a, b in json.loads(p.read_text(encoding="utf-8")).items() if not a.startswith("_")}
    except Exception as e:  # noqa: BLE001
        k.err(f"chinh-sach-che.json không đọc được: {e}"); return
    sai = [f"{a}: '{b}'" for a, b in cs.items() if not TOAN_TU.match(str(b))]
    if sai:
        k.err("chinh-sach-che.json có toán tử không hợp lệ: " + "; ".join(sai))
    thieu = sorted(set(loai) - set(cs))
    if thieu:
        k.err("chinh-sach-che.json chưa có toán tử cho: " + ", ".join(thieu))
    giu = [a for a, b in cs.items() if b == "giu"]
    if giu:
        k.warn("chinh-sach-che.json để nguyên (giu) các loại: " + ", ".join(giu) + "; ghi lý do trong lab-5.md")
    if not sai and not thieu:
        k.ok(f"chinh-sach-che.json: đủ toán tử cho {len(cs)} loại")


def kiem_ma_tran(g: Path, k: KQ):
    rows = doc(g / "ngay-05/ma-tran-truy-cap.csv")
    co = {(r["vai_tro"].strip(), r["lop"].strip()): r for r in rows}
    sai = 0
    for v in VAI_TRO:
        for l in sorted(LOP):
            r = co.get((v, l))
            if not r or not r.get("quyen", "").strip():
                k.err(f"ma-tran-truy-cap.csv: chưa có quyền cho {v} × {l}"); sai += 1; continue
            if r["quyen"].strip().upper() not in QUYEN:
                k.err(f"ma-tran-truy-cap.csv: {v} × {l}: quyền '{r['quyen']}' không thuộc {sorted(QUYEN)}"); sai += 1
            dk = {d.strip() for d in (r.get("dieu_kien") or "").split(";") if d.strip()}
            if dk - DIEU_KIEN:
                k.err(f"ma-tran-truy-cap.csv: {v} × {l}: điều kiện lạ {sorted(dk - DIEU_KIEN)}"); sai += 1
    if not sai:
        k.ok("ma-tran-truy-cap.csv: đủ 4 vai trò × 4 lớp, giá trị hợp lệ")


def kiem_luu_giu(g: Path, k: KQ):
    can = {r["tap_du_lieu"] for r in doc(g / "du-lieu/kho_luu_tru.csv")}
    rows = {r["tap_du_lieu"].strip(): r for r in doc(g / "ngay-05/lich-luu-giu.csv")}
    sai = 0
    for t in sorted(can):
        r = rows.get(t)
        if not r:
            k.err(f"lich-luu-giu.csv thiếu {t}"); sai += 1; continue
        if not (r.get("thoi_han_thang") or "").strip().isdigit():
            k.err(f"{t}: thoi_han_thang phải là số tháng"); sai += 1
        if not (r.get("can_cu") or "").strip():
            k.err(f"{t}: thiếu căn cứ"); sai += 1
        if (r.get("khi_het_han") or "").strip().upper() not in HANH_DONG:
            k.err(f"{t}: khi_het_han phải là một trong {sorted(HANH_DONG)}"); sai += 1
        o = (r.get("owner") or "").strip()
        if not o or CUSTODIAN.search(o):
            k.err(f"{t}: owner phải là chức danh nghiệp vụ"); sai += 1
    if not sai:
        k.ok(f"lich-luu-giu.csv: đủ {len(can)} tập dữ liệu, có căn cứ và việc khi hết hạn")


def kiem_con_trong(g: Path, k: KQ, rel: str):
    p = g / rel
    if not p.exists():
        k.err(f"thiếu {rel}"); return
    # Dòng trích dẫn (">") là hướng dẫn của mẫu, có thể nhắc tới "…"; không tính là ô trống.
    s = "\n".join(d for d in p.read_text(encoding="utf-8").splitlines() if not d.lstrip().startswith(">"))
    n = s.count("…") + len(re.findall(r"<\.\.\.>|Điền ở Ngày [1-5]\b", s))
    if n:
        k.err(f"{rel}: còn {n} chỗ chưa điền (…, <...> hoặc 'Điền ở Ngày')")
    else:
        k.ok(f"{rel}: đã điền đủ")


def kiem_charter(g: Path, k: KQ):
    p = g / "capstone/van-hanh/charter-v0.md"
    if not p.is_file():
        k.err("thiếu capstone/van-hanh/charter-v0.md")
        return
    s = p.read_text(encoding="utf-8")
    for muc in ["## Vai trò", "## Glossary & catalog", "## Lineage và chất lượng dữ liệu", "## Phân loại, truy cập và vòng đời"]:
        a = s.find(muc)
        if a < 0:
            k.err(f"charter-v0.md thiếu mục '{muc[3:]}'"); continue
        b = s.find("\n## ", a + 3)
        doan = s[a:b if b > 0 else None]
        if re.search(r"Điền ở Ngày|…|<\.\.\.>|<link ", doan):
            k.err(f"charter-v0.md: mục '{muc[3:]}' chưa điền xong")
        else:
            k.ok(f"charter-v0.md: mục '{muc[3:]}' đã điền")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m labkit", description="Kiểm hình thức bài Lab Ngày 5.")
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--checkpoint-1", action="store_true", help="kiểm thêm Charter và phiếu tự kiểm Checkpoint 1")
    a = ap.parse_args(argv)
    g = Path(a.path).resolve()
    k = KQ()
    try:
        kiem_phan_loai(g, k)
        loai = kiem_nhan_dien(g, k)
        kiem_che(g, k, loai)
        kiem_ma_tran(g, k)
        kiem_luu_giu(g, k)
    except (OSError, UnicodeError, csv.Error, KeyError, AttributeError) as e:
        k.err(f"Không đọc được dữ liệu kiểm tra: {e}")
    kiem_con_trong(g, k, "ngay-05/lab-5.md")
    if a.checkpoint_1:
        kiem_charter(g, k)
        kiem_con_trong(g, k, "capstone/checkpoint-1.md")
    for s in k.dat:
        print("  ✓ " + s)
    for s in k.canh_bao:
        print("  ! " + s)
    for s in k.loi:
        print("  ✗ " + s)
    if k.loi:
        print(f"\nChưa đủ: {len(k.loi)} lỗi hình thức.")
        return 1
    print("\nSẵn sàng nộp" + (" Checkpoint 1." if a.checkpoint_1 else "."))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
