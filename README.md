# HazhirMarket Clean Reference Edition (Django 5.2)

نسخه تمیز، ماژولار و بدون نقص فنی (۶ ماژول کامل) بازطراحی‌شده بر پایه ساختار فروشگاه هژیر مارکت:
1. **Home / PWA / SEO:** صفحه اصلی تمیز، هدر و فوتر استاندارد، `manifest.webmanifest`، `sitemap.xml`، `robots.txt` و میدلور `301 SEO Redirect`.
2. **Catalog & Comparison:** دسته‌بندی‌های تمیز، جست‌وجو، جدول مقایسه هم‌دسته و نظرات خریداران (بدون برچسب «اصالت تأییدنشده» در کل سایت).
3. **Draft-to-Published Gate & Drive/CSV Importer:** دستور `import_catalog_csv` برای ایمپورت از اکسل/درایو + تبدیل تصاویر به WebP + قفل `Draft` برای کالاهای بدون تأیید.
4. **Cart, Checkout, Payment & Order Tracking:** سبد خرید، پرداخت (آماده اتصال به زرین‌پال)، کاهش موجودی و پیگیری سفارش با کد یکتا.
5. **B2B Wholesale & Callback Leads:** ثبت درخواست مشاوره با اعتبارسنجی شماره موبایل ایران + پورتال فروش عمده.
6. **Production Infra:** آماده استقرار با Gunicorn، WhiteNoise، PostgreSQL و Docker.

## اجرای سریع لوکال
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_hazhir_clean
python manage.py test
python manage.py runserver
```
ورود ادمین: `/admin/` (نام کاربری: `admin` / رمز: `admin12345`)
