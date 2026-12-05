import uuid
from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse

iran_phone_validator = RegexValidator(
    regex=r"^(09\d{9}|\+989\d{9})$",
    message="شماره موبایل معتبر وارد کنید (مثلاً 09186555100 یا +989186555100).",
)


class SiteConfig(models.Model):
    brand_name = models.CharField(max_length=120, default="هژیر مارکت")
    brand_en = models.CharField(max_length=120, default="HAZHIR MARKET")
    tagline = models.CharField(
        max_length=220,
        default="انتخابی آگاهانه برای مراقبت روزانه — ابزارهای زیبایی، اصلاح، عطر و سلامت",
    )
    primary_color = models.CharField(max_length=20, default="#F79A19")
    accent_color = models.CharField(max_length=20, default="#253D4E")
    phone = models.CharField(max_length=30, default="09186555100")
    email = models.EmailField(default="markethazhir@gmail.com")
    address = models.CharField(
        max_length=240,
        default="کردستان، بانه، میدان چومان، پاساژ شهرآفتاب، طبقهٔ زیرزمین",
    )
    working_hours = models.CharField(max_length=120, default="همه‌روزه ۹ صبح تا ۹ شب")
    shipping_note = models.CharField(
        max_length=200,
        default="ارسال سریع و مطمئن از بانه به سراسر کشور",
    )
    telegram_channel = models.URLField(default="https://t.me/hazhirmarket_omdeh")
    telegram_support = models.URLField(default="https://t.me/hazhir_markett")
    instagram_url = models.URLField(default="https://instagram.com/hazhir_markett")
    whatsapp_url = models.URLField(default="https://wa.me/989186555100")

    def __str__(self):
        return self.brand_name


class Category(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, allow_unicode=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="categories/", blank=True, null=True)
    remote_image_url = models.URLField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("store:category_detail", kwargs={"slug": self.slug})

    @property
    def display_image(self):
        if self.image:
            return self.image.url
        return self.remote_image_url or "/static/assets/fallback-card.svg"


class Product(models.Model):
    STATUS_DRAFT = "draft"
    STATUS_PUBLISHED = "published"
    STATUS_ARCHIVED = "archived"
    STATUS_CHOICES = [
        (STATUS_DRAFT, "پیش‌نویس (مخفی در سایت)"),
        (STATUS_PUBLISHED, "منتشر شده (تأییدشده)"),
        (STATUS_ARCHIVED, "بایگانی"),
    ]

    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, allow_unicode=True)
    sku = models.CharField(max_length=80, unique=True)
    brand = models.CharField(max_length=100, blank=True)
    product_type_label = models.CharField(max_length=80, blank=True)
    short_summary = models.CharField(max_length=240, blank=True)
    intro = models.TextField(blank=True)
    usage_guide = models.TextField(blank=True)
    specs = models.JSONField(default=dict, blank=True)
    faqs = models.JSONField(default=list, blank=True)
    price_toman = models.PositiveBigIntegerField(default=0)
    wholesale_price_toman = models.PositiveBigIntegerField(default=0)
    min_wholesale_qty = models.PositiveIntegerField(default=5)
    stock_qty = models.PositiveIntegerField(default=10)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    remote_image_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    warranty_months = models.PositiveIntegerField(default=6)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("store:product_detail", kwargs={"slug": self.slug})

    @property
    def in_stock(self):
        return self.stock_qty > 0 and self.price_toman > 0

    @property
    def effective_wholesale(self):
        return self.wholesale_price_toman or int(self.price_toman * 0.82)

    @property
    def display_image(self):
        if self.image:
            return self.image.url
        return self.remote_image_url or "/static/assets/fallback-card.svg"


class ProductReview(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    author_name = models.CharField(max_length=100)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField()
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.author_name} ({self.rating}/5)"


class Order(models.Model):
    STATUS_PENDING = "pending"
    STATUS_PAID = "paid"
    STATUS_SHIPPED = "shipped"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_PENDING, "در انتظار پرداخت"),
        (STATUS_PAID, "پرداخت شده / در حال آماده‌سازی"),
        (STATUS_SHIPPED, "ارسال شده"),
        (STATUS_CANCELLED, "لغو شده"),
    ]

    reference = models.CharField(max_length=20, unique=True, editable=False)
    full_name = models.CharField(max_length=140)
    phone = models.CharField(max_length=20, validators=[iran_phone_validator])
    city = models.CharField(max_length=100)
    address = models.TextField()
    postal_code = models.CharField(max_length=20, blank=True)
    note = models.TextField(blank=True)
    is_wholesale = models.BooleanField(default=False)
    total_toman = models.PositiveBigIntegerField(default=0)
    payment_ref = models.CharField(max_length=80, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.reference:
            self.reference = f"HM-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reference} - {self.full_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    unit_price_toman = models.PositiveBigIntegerField(default=0)

    @property
    def line_total(self):
        return self.quantity * self.unit_price_toman


class CallbackRequest(models.Model):
    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20, validators=[iran_phone_validator])
    email = models.EmailField(blank=True)
    product_interest = models.CharField(max_length=200)
    is_contacted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} ({self.phone})"


class SeoRedirect(models.Model):
    old_path = models.CharField(max_length=300, unique=True)
    new_path = models.CharField(max_length=300)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.old_path} -> {self.new_path}"
