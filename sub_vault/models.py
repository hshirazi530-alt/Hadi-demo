from datetime import timedelta
from decimal import Decimal
from django.conf import settings
from django.db import models
from django.utils import timezone


class SubscriptionPlan(models.Model):
    name = models.CharField("نام پلن", max_length=140)
    slug = models.SlugField("اسلاگ", unique=True)
    price_usdt = models.DecimalField("قیمت دلاری (USDT)", max_digits=8, decimal_places=2, default=Decimal("15.00"))
    price_toman = models.PositiveIntegerField("معادل تومانی", default=1250000)
    duration_days = models.PositiveIntegerField("مدت اعتبار (روز)", default=30)
    description = models.TextField("امکانات پلن", blank=True)
    is_active = models.BooleanField("فعال", default=True)
    sort_order = models.PositiveIntegerField("ترتیب", default=1)

    class Meta:
        ordering = ["sort_order", "price_usdt"]
        verbose_name = "پلن اشتراک"
        verbose_name_plural = "پلن‌های اشتراک"

    def __str__(self):
        return f"{self.name} (${self.price_usdt} / {self.duration_days} روز)"


class UserSubscription(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "در انتظار تأیید تراکنش"
        ACTIVE = "active", "فعال"
        EXPIRED = "expired", "منقضی‌شده"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="vault_subscriptions", verbose_name="کاربر")
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.PROTECT, verbose_name="پلن")
    payment_method = models.CharField("روش پرداخت", max_length=50, default="USDT (BEP-20)")
    tx_reference = models.CharField("هش تراکنش / کد پیگیری", max_length=160)
    status = models.CharField("وضعیت", max_length=16, choices=Status.choices, default=Status.PENDING, db_index=True)
    starts_at = models.DateTimeField("شروع", null=True, blank=True)
    expires_at = models.DateTimeField("انقضا", null=True, blank=True)
    created_at = models.DateTimeField("تاریخ ثبت", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "اشتراک کاربر"
        verbose_name_plural = "اشتراک‌های کاربران"

    def activate(self):
        now = timezone.now()
        self.status = self.Status.ACTIVE
        self.starts_at = now
        self.expires_at = now + timedelta(days=self.plan.duration_days)
        self.save(update_fields=["status", "starts_at", "expires_at"])

    @property
    def is_valid(self):
        return self.status == self.Status.ACTIVE and self.expires_at and self.expires_at > timezone.now()

    def __str__(self):
        return f"{self.user} — {self.plan.name} ({self.get_status_display()})"


class DigitalAsset(models.Model):
    title = models.CharField("عنوان فایل یا پکیج", max_length=160)
    slug = models.SlugField("اسلاگ", unique=True)
    required_plan = models.ForeignKey(SubscriptionPlan, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="حداقل پلن موردنیاز")
    file = models.FileField("فایل دانلودی", upload_to="vault_files/")
    download_count = models.PositiveIntegerField("تعداد دانلود", default=0)
    is_published = models.BooleanField("منتشرشده", default=True)

    class Meta:
        verbose_name = "فایل اشتراکی"
        verbose_name_plural = "فایل‌های اشتراکی"

    def __str__(self):
        return self.title
