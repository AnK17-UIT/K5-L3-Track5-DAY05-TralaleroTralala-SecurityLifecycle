#!/usr/bin/env python3
"""Chạy ma trận truy cập của nhóm trên 10 yêu cầu truy cập thật của CaseCo.

  python3 scripts/kiem_truy_cap.py

Đọc ngay-05/phan-loai-truong.csv (trường nào thuộc lớp nào) và ngay-05/ma-tran-truy-cap.csv
(vai trò nào được gì với từng lớp, kèm điều kiện), rồi quyết định từng trường của từng yêu cầu
trong du-lieu/yeu-cau-truy-cap.csv. Không có quy tắc nào khớp thì TỪ CHỐI: mặc định là không cấp.

Quyền, từ hẹp tới rộng: KHONG < TONG_HOP < TOKEN < CHE < DAY_DU
  TONG_HOP  chỉ số liệu tổng hợp, không thấy từng người
  TOKEN     thấy mã thay thế ổn định (nối bảng được), không thấy giá trị gốc
  CHE       thấy giá trị đã che một phần, ví dụ 0912 *** *78
  DAY_DU    thấy giá trị gốc
Điều kiện (cột dieu_kien, nhiều điều kiện cách nhau bằng dấu ;): co_ticket, trong_ca."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
THU_TU = ["KHONG", "TONG_HOP", "TOKEN", "CHE", "DAY_DU"]
LOP = ["CONG_KHAI", "NOI_BO", "MAT", "HAN_CHE"]


def doc(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    pl = {f"{r['bang'].strip()}.{r['cot'].strip()}": r for r in doc(GOC / "ngay-05/phan-loai-truong.csv")}
    mt = {}
    for r in doc(GOC / "ngay-05/ma-tran-truy-cap.csv"):
        mt[(r["vai_tro"].strip(), r["lop"].strip())] = r
    yc = doc(GOC / "du-lieu/yeu-cau-truy-cap.csv")
    print("| Yêu cầu | Vai trò | Mục đích | Trường | Lớp | Quyền được cấp | Vì sao |")
    print("|---|---|---|---|---|---|---|")
    tong = {}
    for y in yc:
        ket = []
        for t in y["truong"].split(";"):
            t = t.strip()
            p = pl.get(t)
            if not p or p.get("lop", "").strip() not in LOP:
                ket.append((t, "?", "KHONG", "trường chưa được phân loại"))
                continue
            lop = p["lop"].strip()
            q = mt.get((y["vai_tro"], lop))
            if not q:
                ket.append((t, lop, "KHONG", "không có quy tắc cho vai trò và lớp này"))
                continue
            quyen = q.get("quyen", "").strip().upper() or "KHONG"
            if quyen not in THU_TU:
                ket.append((t, lop, "KHONG", f"quyền '{quyen}' không hợp lệ"))
                continue
            dk = [d.strip() for d in (q.get("dieu_kien") or "").split(";") if d.strip()]
            thieu = [d for d in dk if (d == "co_ticket" and y["co_ticket"] != "co") or (d == "trong_ca" and y["thoi_diem"] != "trong_ca")]
            md = [m.strip() for m in (q.get("muc_dich_duoc_phep") or "").split(";") if m.strip()]
            if thieu:
                ket.append((t, lop, "KHONG", "thiếu điều kiện: " + ", ".join(thieu)))
            elif md and y["muc_dich"] not in md:
                ket.append((t, lop, "KHONG", f"mục đích '{y['muc_dich']}' không nằm trong danh sách cho phép"))
            else:
                ket.append((t, lop, quyen, "theo ma trận"))
        for t, lop, quyen, ly in ket:
            print(f"| {y['ma_yc']} | {y['vai_tro']} | {y['muc_dich']} | {t} | {lop} | **{quyen}** | {ly} |")
        q = [k[2] for k in ket]
        tong[y["ma_yc"]] = "TỪ CHỐI" if all(x == "KHONG" for x in q) else ("CẤP MỘT PHẦN" if "KHONG" in q else "CẤP")
    print("\n" + " · ".join(f"{k}: {v}" for k, v in tong.items()))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
