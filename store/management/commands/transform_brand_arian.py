"""
دستور تبدیل برند فروشگاه به «آرین استور»
سه دسته اصلی: کلاه و شال، لوازم خانگی، لوازم یدکی خودرو

اجرا:  python manage.py transform_brand_arian
- هیچ تغییری در ساختار مدل‌ها/ویوها/قالب‌ها ایجاد نمی‌کند
- فقط SiteConfig + دسته‌بندی‌ها + محصولات + ریدایرکت‌ها را در دیتابیس می‌نویسد
"""
from django.core.management.base import BaseCommand

from store.models import Category, Product, ProductReview, SeoRedirect, SiteConfig


SITE = {
    "brand_name": "آرین استور",
    "brand_en": "ARIAN STORE",
    "tagline": "کلاه، لوازم خانگی و لوازم یدکی خودرو — کیفیت برای هر روز، تک و عمده",
    "primary_color": "#C2703D",
    "accent_color": "#1F3A4D",
    "phone": "09185550123",
    "email": "info@arianstore.example",
    "address": "تهران، بازار بزرگ، سرای امیر، طبقه دوم",
    "working_hours": "همه‌روزه ۹ صبح تا ۹ شب",
    "shipping_note": "ارسال سریع به سراسر کشور با پست و تیپاکس",
    "telegram_channel": "https://t.me/arianstore_omde",
    "telegram_support": "https://t.me/arianstore_support",
    "instagram_url": "https://instagram.com/arian_store",
    "whatsapp_url": "https://wa.me/989185550123",
}

CATEGORIES = [
    (
        "کلاه و شال",
        "kolah-shal",
        "کلاه بافت، کپ، فدورا و شال‌های نرم — تک و عمده برای فصل سرد",
        "/static/assets/imgs/kolah/hero-kolah.jpg",
        1,
    ),
    (
        "لوازم خانگی",
        "khanegi",
        "لوازم برقی آشپزخانه و خانه — از مخلوط‌کن تا کتری برقی",
        "/static/assets/imgs/khanegi/hero-khanegi.jpg",
        2,
    ),
    (
        "لوازم یدکی خودرو",
        "khodro",
        "قطعات مصرفی و ایمنی خودرو — ترمز، فیلتر، چراغ و جلوبندی",
        "/static/assets/imgs/khodro/hero-khodro.jpg",
        3,
    ),
]

PRODUCTS = [
    # ── کلاه و شال ────────────────────────────────────────────
    {
        "category": "kolah-shal",
        "title": "کلاه بافت زمستانی کلاسیک (خاکستری)",
        "slug": "beanie-classic-grey",
        "sku": "AR-KOL-01",
        "brand": "Arian Wool",
        "product_type_label": "کلاه بافت",
        "short_summary": "بافت دولایه پشم-اکریلیک، کش‌بند ارتجاعی، مناسب سرما و ورزش",
        "intro": "کلاه بافت کلاسیک با بافت دولایه و آستر کرکی؛ گرمای بالا با وزن سبک، مناسب پیاده‌روی، اسکی و استفاده روزمره.",
        "usage_guide": "با آب سرد و شوینده ملایم بشویید و در حالت خوابیده خشک کنید تا بافت حفظ شود.",
        "specs": {"جنس": "پشم ۴۰٪ + اکریلیک", "سایز": "Free Size", "رنگ": "خاکستری", "بسته": "تک‌عدد"},
        "faqs": [{"q": "آیا سر خارش دارد؟", "a": "خیر، آستر داخلی نرم و ضدحساسیت است."}],
        "price_toman": 380000,
        "wholesale_price_toman": 290000,
        "min_wholesale_qty": 10,
        "stock_qty": 120,
        "image_url": "/static/assets/imgs/kolah/p1-beanie.jpg",
        "is_featured": True,
    },
    {
        "category": "kolah-shal",
        "title": "کلاه کپ پشمی لبه‌دار (کرم/کاراملی)",
        "slug": "flatcap-camel",
        "sku": "AR-KOL-02",
        "brand": "Arian Wool",
        "product_type_label": "کلاه کپ",
        "short_summary": "کپ پشمی لبه‌دار با آستر ساتن، استایل رسمی و روزمره",
        "intro": "کپ پشمی کلاسیک با طراحی لبه‌دار و آستر ساتن داخلی؛ ترکیب استایل رسمی و راحتی برای آقایان و بانوان.",
        "usage_guide": "با برس نرم گردگیری کنید؛ شست‌وشوی خشک توصیه می‌شود.",
        "specs": {"جنس": "پشم مرینو", "سایز": "S/M/L", "رنگ": "کاراملی", "آستر": "ساتن"},
        "faqs": [{"q": "مناسب فصل تابستان؟", "a": "برای بهار و پاییز سبک مناسب است؛ گزینه تابستانی کتان موجود است."}],
        "price_toman": 520000,
        "wholesale_price_toman": 410000,
        "min_wholesale_qty": 10,
        "stock_qty": 64,
        "image_url": "/static/assets/imgs/kolah/p2-flatcap.jpg",
        "is_featured": True,
    },
    {
        "category": "kolah-shal",
        "title": "کلاه فدورا نمدی سامبررو (سرمه‌ای)",
        "slug": "fedora-navy",
        "sku": "AR-KOL-03",
        "brand": "Arian Hat",
        "product_type_label": "کلاه فدورا",
        "short_summary": "نمد فشرده، نوار تزئینی، لبه حفاظ‌دار — مناسب مراسم و عکاسی",
        "intro": "فدورای نمدی با فرم کلاسیک سامبررو و نوار مخملی؛ انتخابی شیک برای مراسم، عکاسی و استایل شهر.",
        "usage_guide": "با برس نمدی تمیز کنید و از قرار دادن روی سطح خیس خودداری کنید.",
        "specs": {"جنس": "نمد پشمی", "سایز": "56/58/60", "رنگ": "سرمه‌ای", "نوار": "مخمل"},
        "faqs": [{"q": "فرم کلاه را نگه می‌دارد؟", "a": "بله، نمد فشرده فرم را در استفاده روزمره حفظ می‌کند."}],
        "price_toman": 1250000,
        "wholesale_price_toman": 980000,
        "min_wholesale_qty": 6,
        "stock_qty": 28,
        "image_url": "/static/assets/imgs/kolah/p3-fedora.jpg",
        "is_featured": True,
    },
    {
        "category": "kolah-shal",
        "title": "شال پشمی مرینو طرح چهارخانه (سبز-کرم)",
        "slug": "scarf-merino-plaid",
        "sku": "AR-KOL-04",
        "brand": "Arian Wool",
        "product_type_label": "شال",
        "short_summary": "پشم مرینو، ابعاد ۱۸۰×۳۵ سانتیمتر، ضدخارش و سبک",
        "intro": "شال پشمی مرینوی نرم با طرح چهارخانه؛ گرم، سبک و ضدخارش، مناسب هدیه و استفاده روزانه.",
        "usage_guide": "شست‌وشو با برنامه پشم و آب سرد؛ خشک کردن در سایه.",
        "specs": {"جنس": "پشم مرینو", "ابعاد": "۱۸۰×۳۵ سانتی‌متر", "رنگ": "سبز-کرم", "ضدخارش": "بله"},
        "faqs": [{"q": "مناسب هدیه است؟", "a": "بله، با بسته‌بندی هدیه ارسال می‌شود."}],
        "price_toman": 690000,
        "wholesale_price_toman": 540000,
        "min_wholesale_qty": 10,
        "stock_qty": 90,
        "image_url": "/static/assets/imgs/kolah/p4-scarf.jpg",
        "is_featured": False,
    },
    # ── لوازم خانگی ───────────────────────────────────────────
    {
        "category": "khanegi",
        "title": "مخلوط‌کن شیشه‌ای ۱.۵ لیتری ۱۰۰۰ وات",
        "slug": "blender-glass-1500",
        "sku": "AR-KHN-01",
        "brand": "Arian Home",
        "product_type_label": "مخلوط‌کن",
        "short_summary": "پارچ شیشه‌ای مقاوم، موتور ۱۰۰۰ وات، ۴ تیغه استیل، ۲ سرعت + پالس",
        "intro": "مخلوط‌کن شیشه‌ای با موتور قوی ۱۰۰۰ وات و پارچ ۱.۵ لیتری؛ مناسب اسموتی، سس و غذای کودک با شست‌وشوی آسان.",
        "usage_guide": "پیش از هر استفاده اطمینان حاصل کنید درپوش قفل شده است؛ از مواد داغ پرهیز کنید.",
        "specs": {"توان": "۱۰۰۰ وات", "ظرفیت": "۱.۵ لیتر", "جنس پارچ": "شیشه بوروسیلیکات", "تیغه": "۴ پره استیل"},
        "faqs": [{"q": "ضمانت دارد؟", "a": "۱۲ ماه ضمانت تعویض موتور در صورت نقص فنی."}],
        "price_toman": 2450000,
        "wholesale_price_toman": 1980000,
        "min_wholesale_qty": 6,
        "stock_qty": 45,
        "image_url": "/static/assets/imgs/khanegi/p1-blender.jpg",
        "is_featured": True,
    },
    {
        "category": "khanegi",
        "title": "کتری برقی استیل ۱.۸ لیتری",
        "slug": "kettle-steel-1800",
        "sku": "AR-KHN-02",
        "brand": "Arian Home",
        "product_type_label": "کتری برقی",
        "short_summary": "بدنه استیل ضدزنگ، قطع‌کن خودکار، ۱۸۰۰ وات، صفحه گرم‌کن مخفی",
        "intro": "کتری برقی استیل با ظرفیت ۱.۸ لیتر و قطع‌کن خودکار؛ جوش سریع برای چای و آب گرم روزانه.",
        "usage_guide": "از پر کردن بیش از خط حداکثر خودداری کنید؛ رسوب‌زدایی ماهانه با سرکه رقیق.",
        "specs": {"توان": "۱۸۰۰ وات", "ظرفیت": "۱.۸ لیتر", "بدنه": "استیل ۳۰۴", "قطع‌کن خودکار": "دارد"},
        "faqs": [{"q": "چای‌ساز هم دارد؟", "a": "این مدل تک‌کاره است؛ مدل چای‌سازدار در همین دسته موجود است."}],
        "price_toman": 1180000,
        "wholesale_price_toman": 920000,
        "min_wholesale_qty": 8,
        "stock_qty": 88,
        "image_url": "/static/assets/imgs/khanegi/p2-kettle.jpg",
        "is_featured": True,
    },
    {
        "category": "khanegi",
        "title": "تست دو سلاپی رترو (کرم/کروم)",
        "slug": "toaster-retro-2slice",
        "sku": "AR-KHN-03",
        "brand": "Arian Home",
        "product_type_label": "تست",
        "short_summary": "۲ سلاپی، ۷ درجه برشته‌ای، سینی زیر، بدنه رترو کرم/کروم",
        "intro": "تست رترو با ۷ درجه تنظیم برشته‌ای و سینی جمع‌آوری خرده؛ استایل خاص برای آشپزخانه مدرن.",
        "usage_guide": "پس از استفاده سینی زیر را خالی کنید؛ شست‌وشو تنها با پارچه نمدار.",
        "specs": {"تعداد سلاپ": "۲", "درجات": "۷", "توان": "۸۰۰ وات", "رنگ": "کرم/کروم"},
        "faqs": [{"q": "نان تست ضخیم جا می‌شود؟", "a": "بله، شیارهای پهن برای برش‌های ضخیم طراحی شده‌اند."}],
        "price_toman": 980000,
        "wholesale_price_toman": 760000,
        "min_wholesale_qty": 8,
        "stock_qty": 70,
        "image_url": "/static/assets/imgs/khanegi/p3-toaster.jpg",
        "is_featured": False,
    },
    {
        "category": "khanegi",
        "title": "اسپرسوساز رومیزی مشکی مات",
        "slug": "espresso-compact-black",
        "sku": "AR-KHN-04",
        "brand": "Arian Home",
        "product_type_label": "اسپرسوساز",
        "short_summary": "فشار ۲۰ بار، بخاردهی شیر، مخزن ۱.۲ لیتر، مناسب کافه‌خانگی",
        "intro": "اسپرسوساز جمع‌وجمع با پمپ ۲۰ بار و بازوی بخار؛ کافه‌ای خانگی برای اسپرسو و کاپوچینو.",
        "usage_guide": "دیسک شیر را پس از هر استفاده تمیز کنید؛ آب‌گیری ماهانه توصیه می‌شود.",
        "specs": {"فشار": "۲۰ بار", "مخزن": "۱.۲ لیتر", "توان": "۱۳۵۰ وات", "جنس بدنه": "فلز مات"},
        "faqs": [{"q": "قرص و پودر معمولی کار می‌کند؟", "a": "برای پودر اسپرسو ریزآسیاب مناسب است."}],
        "price_toman": 3850000,
        "wholesale_price_toman": 3150000,
        "min_wholesale_qty": 4,
        "stock_qty": 22,
        "image_url": "/static/assets/imgs/khanegi/hero-khanegi.jpg",
        "is_featured": True,
    },
    # ── لوازم یدکی خودرو ──────────────────────────────────────
    {
        "category": "khodro",
        "title": "دیسک ترمز جلو ونتیله (پژو/سمند)",
        "slug": "brake-disc-front",
        "sku": "AR-KHD-01",
        "brand": "AutoPart Pro",
        "product_type_label": "دیسک ترمز",
        "short_summary": "چدن GG20، ونتیله، قطر ۲۶۶ میلی‌متر، جفت",
        "intro": "دیسک ترمز جلو ونتیله با چدن ریختگی GG20؛ دفع حرارت بهتر و ترمزگیری پایدار در ترافیک شهری.",
        "usage_guide": "نصب حتماً توسط مکانیک؛ ۲۰۰ کیلومتر اول ترمزگیری نرم انجام شود.",
        "specs": {"قطر": "۲۶۶ میلی‌متر", "ضخامت": "۲۲ میلی‌متر", "جنس": "چدن GG20", "تعداد": "جفت"},
        "faqs": [{"q": "با لنت فعلی سازگار است؟", "a": "بله، برای لنت‌های استاندارد پژو/سمند مناسب است."}],
        "price_toman": 1480000,
        "wholesale_price_toman": 1190000,
        "min_wholesale_qty": 5,
        "stock_qty": 40,
        "image_url": "/static/assets/imgs/khodro/p1-brake-disc.jpg",
        "is_featured": True,
    },
    {
        "category": "khodro",
        "title": "چراغ جلو کامل هایدروژن (چپ/راست)",
        "slug": "headlight-assembly",
        "sku": "AR-KHD-02",
        "brand": "AutoPart Pro",
        "product_type_label": "چراغ جلو",
        "short_summary": "پلی‌کربنات ضدخش، لنز شفاف، همراه لامپ، سازگار با سدان‌های داخلی",
        "intro": "مجموعه چراغ جلو با لنز شفاف و بدنه پلی‌کربنات مقاوم؛ روشنایی یکنواخت و نصب بدون تغییر سیم‌کشی.",
        "usage_guide": "پس از نصب، تنظیم ارتفاع نور در تعمیرگاه انجام شود.",
        "specs": {"جنس لنز": "پلی‌کربنات", "لامپ همراه": "بله", "جهت": "چپ/راست", "ضدآب": "IP65"},
        "faqs": [{"q": "برای سال‌های مختلف سازگار است؟", "a": "برای مدل‌های ذکرشده در جدول سازگاری فروشگاه."}],
        "price_toman": 4650000,
        "wholesale_price_toman": 3890000,
        "min_wholesale_qty": 2,
        "stock_qty": 12,
        "image_url": "/static/assets/imgs/khodro/p2-headlight.jpg",
        "is_featured": True,
    },
    {
        "category": "khodro",
        "title": "فیلتر روغن با شیر یک‌طرفه",
        "slug": "oil-filter-oneway",
        "sku": "AR-KHD-03",
        "brand": "AutoPart Pro",
        "product_type_label": "فیلتر روغن",
        "short_summary": "کاغذ فیلتر تراکم بالا، شیر یک‌طرفه، اورینگ مقاوم",
        "intro": "فیلتر روغن با کاغذ فیلتر چندلایه و شیر یک‌طرفه؛ جلوگیری از خشک‌راه‌افتادگی هنگام استارت.",
        "usage_guide": "همراه با تعویض روغن و در بازه توصیه‌شده خودرو تعویض شود.",
        "specs": {"نوع": "پیچی", "شیر یک‌طرفه": "دارد", "کاغذ": "سلولزی چندلایه", "سازگاری": "موتورهای بنزینی رایج"},
        "faqs": [{"q": "هر چند کیلومتر تعویض؟", "a": "طبق دفترچه خودرو معمولاً هر ۵٬۰۰۰ تا ۱۰٬۰۰۰ کیلومتر."}],
        "price_toman": 185000,
        "wholesale_price_toman": 140000,
        "min_wholesale_qty": 20,
        "stock_qty": 300,
        "image_url": "/static/assets/imgs/khodro/p3-oil-filter.jpg",
        "is_featured": False,
    },
    {
        "category": "khodro",
        "title": "کمک‌فنر جلو و فنر لول‌ماری (جفت)",
        "slug": "shock-absorber-pair",
        "sku": "AR-KHD-04",
        "brand": "AutoPart Pro",
        "product_type_label": "کمک‌فنر",
        "short_summary": "گاز-روغن، فنر لول‌ماری، جفت، مناسب جاده شهری",
        "intro": "کمک‌فنر گاز-روغنی با فنر لول‌ماری مقاوم؛ افزایش پایداری و کاهش ضربه در مسیرهای ناهموار.",
        "usage_guide": "همیشه جفت تعویض شود؛ پس از نصب تنظیم فرمان انجام گیرد.",
        "specs": {"نوع": "گاز-روغن", "تعداد": "جفت", "فنر": "لول‌ماری", "ضمانت": "۶ ماه"},
        "faqs": [{"q": "راحتی سواری بهتر می‌شود؟", "a": "بله، کاهش نوسان و تثبیت بیشتر در پیچ."}],
        "price_toman": 2980000,
        "wholesale_price_toman": 2490000,
        "min_wholesale_qty": 3,
        "stock_qty": 24,
        "image_url": "/static/assets/imgs/khodro/p4-shock.jpg",
        "is_featured": True,
    },
]


class Command(BaseCommand):
    help = "تبدیل برند به «آرین استور» برای کلاه/لوازم خانگی/لوازم یدکی خودرو — بدون تغییر ساختار پروژه"

    def handle(self, *args, **options):
        # 1) برند
        SiteConfig.objects.update_or_create(id=1, defaults=SITE)
        self.stdout.write("✓ SiteConfig → آرین استور")

        # 2) دسته‌بندی‌ها: سه دسته اصلی جایگزین قبلی‌ها (قبلی‌ها آرشیو می‌شوند)
        #    چون Product.category از نوع PROTECT است، فقط آن‌هایی که محصول ندارند حذف می‌شوند.
        old_categories = Category.objects.exclude(slug__in=[c[1] for c in CATEGORIES])
        slug_map = {}
        for name, slug, desc, img, order in CATEGORIES:
            c, _ = Category.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "description": desc,
                    "remote_image_url": img,
                    "sort_order": order,
                },
            )
            slug_map[slug] = c
        self.stdout.write(f"✓ دسته‌بندی‌ها → {', '.join(slug_map)}")

        # 3) انتقال محصولات قدیمی به «بایگانی» (بدون حذف)
        archived = Product.objects.exclude(sku__startswith="AR-").update(
            status=Product.STATUS_ARCHIVED
        )
        self.stdout.write(f"✓ {archived} محصول قدیمی بایگانی شد (هیچ داده‌ای حذف نشد)")

        # 4) محصولات جدید
        created_cnt = 0
        for pd in PRODUCTS:
            data = {k: v for k, v in pd.items() if k not in ("category", "image_url")}
            data["remote_image_url"] = pd["image_url"]
            data["category"] = slug_map[pd["category"]]
            data["status"] = Product.STATUS_PUBLISHED
            p, created = Product.objects.update_or_create(sku=pd["sku"], defaults=data)
            created_cnt += int(created)
        self.stdout.write(f"✓ {len(PRODUCTS)} محصول جدید ({created_cnt} تازه ساخته شد)")

        # 5) نظرات نمونه
        review_product = Product.objects.filter(sku="AR-KOL-01").first()
        if review_product and not ProductReview.objects.filter(product=review_product).exists():
            ProductReview.objects.create(
                product=review_product,
                author_name="سارا کریمی",
                rating=5,
                comment="بافتش نرم و گرمه، سایز دقیق و بسته‌بندی تمیز بود.",
            )
            ProductReview.objects.create(
                product=review_product,
                author_name="مهدی رضایی",
                rating=4,
                comment="برای هدیه گرفتم، کیفیت خوبی داشت و سریع رسید.",
            )
            self.stdout.write("✓ نظرات نمونه ثبت شد")

        # 6) ریدایرکت‌های قدیمی هژیر → مسیرهای جدید سازگار
        redirects = [
            ("/category/personal-care/", "/category/kolah-shal/"),
            ("/category/perfumes/", "/category/khanegi/"),
            ("/category/digital-accessories/", "/category/khodro/"),
            ("/category/health/", "/category/khanegi/"),
            ("/category/home-appliances/", "/category/khanegi/"),
        ]
        for old, new in redirects:
            SeoRedirect.objects.update_or_create(
                old_path=old, defaults={"new_path": new, "is_active": True}
            )
        self.stdout.write(f"✓ {len(redirects)} ریدایرکت SEO به‌روزرسانی شد")

        self.stdout.write(self.style.SUCCESS(
            "آرین استور آماده است — همان پروژه، بدون تغییر در ساختار، با سه دسته جدید."
        ))
