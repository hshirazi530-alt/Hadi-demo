#!/usr/bin/env bash
# ============================================================
#  هژیر مارکت — اجرای کامل لوکال (Linux / macOS / Git-Bash)
#  HazhirMarket — One-command local runner
# ============================================================
set -e
cd "$(dirname "$0")"

echo "==> 1/4 نصب پیش‌نیازها (Requirements)"
pip install -q -r requirements.txt

echo "==> 2/4 مایگریت دیتابیس (Migrations)"
python3 manage.py migrate

echo "==> 3/4 بارگذاری داده‌های فروشگاه (Seed data)"
python3 manage.py seed_hazhir_clean

echo "==> 4/4 اجرای سرور (Server)"
echo ""
echo "  ➜  سایت:  http://127.0.0.1:8000/"
echo "  ➜  ادمین: http://127.0.0.1:8000/admin/  (admin / admin12345)"
echo ""
python3 manage.py runserver 0.0.0.0:8000
