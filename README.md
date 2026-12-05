# 🛍️ آرین استور — پلتفرم فروشگاهی کامل با جنگو ۵.۲

**Arian Store** — یک فروشگاه آنلاین کامل، فارسی/RTL و آماده‌ی تولید با **Django 5.2** + **Python 3.12**
کاتالوگ · سبد خرید · چک‌اوت · پرداخت · رهگیری سفارش · فروش عمده B2B · پنل ادمین · SEO · PWA · Docker

[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=flat-square&logo=django)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/Tests-5%2F5%20passing-brightgreen?style=flat-square)](#-تست)
[![License](https://img.shields.io/badge/License-Commercial-orange?style=flat-square)](LICENSE_COMMERCIAL.md)
[![Deploy](https://img.shields.io/badge/Deploy-Render%20%7C%20Docker-46E3B7?style=flat-square)](#-استقرار)

---

## 📸 گالری

![Arian Store — 9 screens overview](docs/screenshots/gallery_grid.jpg)

| صفحه اصلی | کاتالوگ | صفحه محصول |
|---|---|---|
| ![](docs/screenshots/home.jpg) | ![](docs/screenshots/products.jpg) | ![](docs/screenshots/product_detail.jpg) |

| فروش عمده B2B | رهگیری سفارش | اشتراک |
|---|---|---|
| ![](docs/screenshots/wholesale.jpg) | ![](docs/screenshots/order_track.jpg) | ![](docs/screenshots/subscriptions.jpg) |

---

## ✨ امکانات (۶ ماژول کامل)

| # | ماژول | توضیح |
|---|-------|-------|
| 1 | **ویترین و SEO** | صفحه اصلی با اسلایدر ۶ اسلایدی، بنرها، جدول مقایسه، `manifest.webmanifest`، `sitemap.xml`، `robots.txt`، میدل‌ور ریدایرکت ۳۰۱ |
| 2 | **کاتالوگ و نظرات** | دسته‌بندی، جستجو، صفحه محصول با مشخصات/سوالات متداول، نظرات خریداران با امتیاز |
| 3 | **ایمپورت کاتالوگ** | دستور `import_catalog_csv` + تبدیل تصویر به WebP + قفل Draft (کالای تأییدنشده منتشر نمی‌شود) |
| 4 | **سبد، پرداخت، رهگیری** | سبد سشن‌محور، چک‌اوت، اتصال زرین‌پال، کاهش خودکار موجودی، کد پیگیری یکتا `HM-XXXXXXXX` |
| 5 | **فروش عمده B2B** | پورتال استعلام عمده، حداقل سفارش، قیمت عمده هر کالا، فرم Callback با اعتبارسنجی موبایل ایرانی |
| 6 | **زیرساخت تولید** | Gunicorn + WhiteNoise + PostgreSQL + Docker + `render.yaml` (استقرار یک‌کلیکی) |

---

## 🚀 اجرای سریع

### ویندوز (دوبار کلیک)
```
RUN_WINDOWS.bat
```

### لینوکس / مک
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
python manage.py transform_brand_arian     # تبدیل برند به آرین استور
python manage.py runserver
```

### 🖥️ دسترسی‌ها
- 🏠 سایت: **http://127.0.0.1:8000/**
- 🔐 ادمین: **http://127.0.0.1:8000/admin/** — `admin` / `admin12345`

---

## 📦 استقرار

### Render.com (یک‌کلیکی)
1. مخزن را به Render متصل کنید → **New +** → **Blueprint** → انتخاب مخزن
2. Render فایل `render.yaml` را خودکار می‌خواند → **Apply**
3. بعد از ۵–۱۰ دقیقه سایت روی `https://YOUR-NAME.onrender.com` بالا می‌آید

### Docker
```bash
docker compose up --build
```

### متغیرهای محیطی (.env)
```env
SECRET_KEY=your-long-random-secret
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
CSRF_TRUSTED_ORIGINS=https://yourdomain.com
DATABASE_URL=postgres://user:pass@host:5432/db   # اختیاری
ZARINPAL_MERCHANT_ID=your-merchant-id            # اختیاری
```

---

## 🗂️ ساختار پروژه

```
├── manage.py
├── config/                  # settings, urls, wsgi
├── store/                   # اپ اصلی فروشگاه
│   ├── models.py            # 8 مدل: Category, Product, Order, Review, SiteConfig, SeoRedirect ...
│   ├── views.py             # 21 ویو (خانه → کاتالوگ → سبد → پرداخت → رهگیری)
│   ├── forms.py             # چک‌اوت، نظرات، عمده، Callback
│   ├── middleware.py        # ریدایرکت ۳۰۱ SEO
│   ├── sitemaps.py
│   └── management/commands/
│       ├── seed_hazhir_clean.py       # داده نمونه
│       ├── transform_brand_arian.py   # تبدیل برند به آرین استور
│       └── import_catalog_csv.py      # ایمپورت CSV
├── sub_vault/               # ماژول اشتراک دیجیتال (3 مدل)
├── templates/               # 13 قالب RTL فارسی
├── static/                  # CSS + تصاویر
├── media/                   # تصاویر محصولات
├── docs/screenshots/        # گالری این README
├── Dockerfile · docker-compose.yml · render.yaml · build.sh · Procfile
└── LICENSE_COMMERCIAL.md    # لایسنس تجاری دوزبانه
```

---

## ⚙️ استفاده در پروژهٔ دیگر

| هدف | روش |
|---|---|
| **تغییر برند** | ادمین → `SiteConfig` (نام، لوگو، رنگ، تلفن، آدرس) |
| **رنگ‌ها** | `primary_color` `#C2703D` · `accent_color` `#1F3A4D` در همان صفحه |
| **درگاه زرین‌پال** | متغیر `ZARINPAL_MERCHANT_ID` |
| **PostgreSQL** | متغیر `DATABASE_URL` |
| **ایمپورت محصولات** | `python manage.py import_catalog_csv مسیر/فایل.csv` |
| **محصولات واقعی** | ادمین → Products → وضعیت را `Published` کنید |

---

## 🧪 تست

```bash
python manage.py test
# Ran 5 tests — OK
```

---

## 📄 لایسنس

**لایسنس تجاری** — یک فروشگاه زنده، تغییر آزاد، بدون فروش مجدد. جزئیات: [LICENSE_COMMERCIAL.md](LICENSE_COMMERCIAL.md)

## 📬 ارتباط

- GitHub: [hshirazi530-alt/Hadi-demo](https://github.com/hshirazi530-alt/Hadi-demo)
- Telegram: `@arianstore_support`
