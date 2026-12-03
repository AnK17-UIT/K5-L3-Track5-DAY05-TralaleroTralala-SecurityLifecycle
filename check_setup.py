#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 5: Python, các file của lab, chạy thử ba script. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/chat_dev.csv", "du-lieu/chat_dev_nhan.csv", "du-lieu/chat_kiem.csv", "du-lieu/danh-muc-truong.csv",
          "du-lieu/yeu-cau-truy-cap.csv", "du-lieu/kho_luu_tru.csv", "du-lieu/giu_phap_ly.csv",
          "ngay-05/nhan-dien.json", "ngay-05/chinh-sach-che.json", "ngay-05/phan-loai-truong.csv",
          "ngay-05/ma-tran-truy-cap.csv", "ngay-05/lich-luu-giu.csv"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["scripts/quet_pii.py", "scripts/kiem_truy_cap.py", "scripts/kiem_luu_giu.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / s)], cwd=G,
                       capture_output=True, encoding="utf-8")
    if r.returncode:
        print(f"✗ {s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ {s} chạy được")
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
