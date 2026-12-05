from django.contrib import admin
from .models import DigitalAsset, SubscriptionPlan, UserSubscription


@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "price_usdt", "price_toman", "duration_days", "is_active")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(UserSubscription)
class UserSubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "payment_method", "tx_reference", "status", "expires_at")
    list_filter = ("status", "payment_method")
    actions = ["approve_and_activate"]

    @admin.action(description="تأیید تراکنش و فعال‌سازی اشتراک‌های انتخاب‌شده")
    def approve_and_activate(self, request, queryset):
        for sub in queryset:
            sub.activate()
        self.message_user(request, f"{queryset.count()} اشتراک فعال شد.")


@admin.register(DigitalAsset)
class DigitalAssetAdmin(admin.ModelAdmin):
    list_display = ("title", "required_plan", "download_count", "is_published")
    prepopulated_fields = {"slug": ("title",)}
