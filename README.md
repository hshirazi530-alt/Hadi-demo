# 🛍️ هژیر مارکت — نسخه کامل و آفلاین (Django 5.2)

**کپی کامل، ماژولار و قابل‌اجرای فروشگاه [hazhirmarket.com](https://hazhirmarket.com/)** — با همهٔ تصاویر لوکال‌شده و آمادهٔ استفاده در هر پروژهٔ دیگر.

> 🔁 این مخزن جایگزین نسخهٔ ناقص قبلی است. نسخهٔ قدیمی در شاخهٔ [`legacy-backup-v0`](../../tree/legacy-backup-v0) و تگ `legacy-main-snapshot` محفوظ است.

---

## ✨ امکانات (۶ ماژول کامل)

| # | ماژول | توضیح |
|---|-------|-------|
| 1 | **صفحه اصلی / PWA / SEO** | اسلایدر ۶ اسلایدی تمام‌عرض، ۴ بنر تحریریه، `manifest.webmanifest`، `sitemap.xml`، `robots.txt`، میدل‌ور ریدایرکت ۳۰۱ SEO |
| 2 | **کاتالوگ و مقایسه** | دسته‌بندی‌ها، جست‌وجوی محصولات، جدول مقایسه محصولات هم‌دسته، نظرات خریداران |
| 3 | **ایمپورت کاتالوگ** | دستور `import_catalog_csv` برای ایمپورت از Excel/CSV/Drive + تبدیل خودکار WebP + قفل Draft (کالای تأییدنشده منتشر نمی‌شود) |
| 4 | **سبد، پرداخت و پیگیری** | سبد سشن‌محور، چک‌اوت، پرداخت (آمادهٔ زرین‌پال)، کاهش خودکار موجودی، پیگیری با کد یکتا `HM-XXXXXXXX` |
| 5 | **فروش عمده (B2B)** | پورتال استعلام عمده با اعتبارسنجی موبایل ایرانی، فرم درخواست تماس (Callback)، API ثبت سرنخ |
| 6 | **زیرساخت تولید** | Gunicorn + WhiteNoise + PostgreSQL + Docker (`Dockerfile` / `docker-compose.yml`) |

---

## 🚀 اجرای سریع

### ویندوز (دوبار کلیک)
```
RUN_WINDOWS.bat
```

### لینوکس / مک / Git-Bash
```bash
bash RUN_LOCAL.sh
```

### دستی
```bash
python -m venv .venv
# ویندوز: .venv\Scripts\activate    لینوکس/مک: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_hazhir_clean
python manage.py runserver
```

### 🖥️ دسترسی‌ها
- 🏠 سایت: **http://127.0.0.1:8000/**
- 🔐 ادمین: **http://127.0.0.1:8000/admin/** — `admin` / `admin12345`

---

## 📸 تصاویر

هر **۳۶ تصویر** سایت اصلی (لوگو، اسلایدرها، بنرها، دسته‌بندی‌ها و ۱۸ عکس محصول) دانلود و در `static/` و `media/` لوکال شده‌اند. **سایت بدون اینترنت هم کامل نمایش داده می‌شود.**

---

## 🗂️ ساختار پروژه

```
├── manage.py
├── config/                  # settings, urls, wsgi
├── store/                   # اپ اصلی فروشگاه
│   ├── models.py            # Category, Product, Order, Review, SiteConfig, SeoRedirect
│   ├── views.py             # ۲۶ ویو (خانه → کاتالوگ → سبد → پرداخت → رهگیری)
│   ├── forms.py             # فرم‌های چک‌اوت، نظرات، عمده، Callback
│   ├── middleware.py        # ریدایرکت ۳۰۱ SEO
│   ├── sitemaps.py
│   └── management/commands/
│       ├── seed_hazhir_clean.py       # دادهٔ دقیق هژیر مارکت
│       └── import_catalog_csv.py      # ایمپورت کاتالوگ CSV
├── sub_vault/               # ماژول اشتراک دیجیتال
├── templates/               # قالب‌های RTL فارسی
├── static/                  # CSS + تصاویر سایت (لوکال)
└── media/                   # تصاویر محصولات (لوکال)
```

---

## ⚙️ استفاده در پروژهٔ دیگر

1. **برند**: در ادمین → `SiteConfig` نام، لوگو، رنگ‌ها، تلفن، آدرس را تغییر دهید.
2. **رنگ‌ها**: اصلی `#F79A19` و تأکیدی `#253D4E` در همان صفحه قابل تغییرند.
3. **زرین‌پال**: متغیر `ZARINPAL_MERCHANT_ID` را ست کنید.
4. **دیتابیس**: متغیر `DATABASE_URL` (PostgreSQL) — پیش‌فرض SQLite.
5. **ایمپورت محصولات**:
   ```bash
   python manage.py import_catalog_csv مسیر/فایل.csv
   ```
6. **قبل از استقرار**: `SECRET_KEY` و `DEBUG=False` را در متغیرهای محیطی ست کنید (نمونه: `.env.example`).

---

## 🧪 تست

```bash
python manage.py test
# Ran 5 tests — OK
```

## 📄 مجوز
MIT — فایل `LICENSE` را ببینید.
