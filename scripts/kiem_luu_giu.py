#!/usr/bin/env python3
"""Áp lịch lưu giữ của nhóm lên kho dữ liệu CaseCo và in việc phải làm.

  python3 scripts/kiem_luu_giu.py [--ngay 2026-12-03]

Đọc ngay-05/lich-luu-giu.csv, du-lieu/kho_luu_tru.csv và du-lieu/giu_phap_ly.csv.
Dữ liệu năm Y hết hạn vào ngày cuối của tháng thứ thoi_han_thang tính sau 31/12 năm Y.
Dữ liệu đang bị giữ pháp lý (legal hold) thì không xóa, dù đã hết hạn."""
from __future__ import annotations

import argparse
import calendar
import csv
import sys
from datetime import date
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
HANH_DONG = {"XOA", "AN_DANH", "LUU_TRU_LANH"}


def doc(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ngay", default="2026-12-03")
    a = ap.parse_args(argv)
    hom_nay = date.fromisoformat(a.ngay)
    lich = {r["tap_du_lieu"].strip(): r for r in doc(GOC / "ngay-05/lich-luu-giu.csv")}
    kho = doc(GOC / "du-lieu/kho_luu_tru.csv")
    giu = doc(GOC / "du-lieu/giu_phap_ly.csv")

    def dang_giu(tap, nam):
        for g in giu:
            if g["tap_du_lieu"] == tap and int(g["tu_nam"]) <= nam <= int(g["den_nam"]):
                if not g["het_hieu_luc"] or date.fromisoformat(g["het_hieu_luc"]) >= hom_nay:
                    return g["ly_do"]
        return None

    print(f"# Lịch lưu giữ áp vào ngày {hom_nay}")
    print("| Tập dữ liệu | Năm | Số dòng | Việc | Vì sao |")
    print("|---|---:|---:|---|---|")
    tong = {}
    for k in kho:
        tap, nam, n = k["tap_du_lieu"], int(k["nam"]), int(k["so_dong"])
        l = lich.get(tap)
        if not l or not (l.get("thoi_han_thang") or "").strip():
            viec, ly = "CHƯA CÓ LỊCH", "thiếu dòng hoặc thiếu thời hạn trong lich-luu-giu.csv"
        elif not l["thoi_han_thang"].strip().isdigit():
            viec, ly = "CHƯA CÓ LỊCH", f"thời hạn '{l['thoi_han_thang']}' không phải số tháng"
        else:
            th = int(l["thoi_han_thang"])
            m = 12 + th
            yy, mm = nam + (m - 1) // 12, (m - 1) % 12 + 1
            het = date(yy, mm, calendar.monthrange(yy, mm)[1])
            ly_giu = dang_giu(tap, nam)
            if het >= hom_nay:
                viec, ly = "GIỮ", f"còn hạn tới {het}"
            elif ly_giu:
                viec, ly = "GIỮ PHÁP LÝ", f"hết hạn {het} nhưng đang giữ: {ly_giu}"
            else:
                hd = (l.get("khi_het_han") or "").strip().upper()
                viec = hd if hd in HANH_DONG else "CHƯA RÕ VIỆC"
                ly = f"hết hạn {het}"
        so = f"{n:,}".replace(",", ".")
        print(f"| {tap} | {nam} | {so} | **{viec}** | {ly} |")
        tong[viec] = tong.get(viec, 0) + n
    print("\nTổng số dòng theo việc: " + " · ".join(f"{k}: {v:,}".replace(",", ".") for k, v in sorted(tong.items())))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
