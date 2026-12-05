#!/usr/bin/env bash
# Render.com build script
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput
python manage.py seed_hazhir_clean || true
python manage.py transform_brand_arian || true
