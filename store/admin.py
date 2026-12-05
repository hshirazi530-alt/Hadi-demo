from django.contrib import admin
from .models import (
    CallbackRequest,
    Category,
    Order,
    OrderItem,
    Product,
    ProductReview,
    SeoRedirect,
    SiteConfig,
)


@admin.register(SiteConfig)
class SiteConfigAdmin(admin.ModelAdmin):
    list_display = ("brand_name", "phone", "email", "primary_color")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "sort_order")
    prepopulated_fields = {"slug": ("name",)}


@admin.action(description="انتشار گروهی کالاهای تأییدشده (Draft → Published)")
def bulk_publish(modeladmin, request, queryset):
    queryset.update(status=Product.STATUS_PUBLISHED)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "sku", "category", "price_toman", "wholesale_price_toman", "stock_qty", "status")
    list_filter = ("status", "category", "is_featured")
    search_fields = ("title", "sku", "brand")
    prepopulated_fields = {"slug": ("title",)}
    actions = [bulk_publish]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "quantity", "unit_price_toman")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("reference", "full_name", "phone", "total_toman", "is_wholesale", "status", "created_at")
    list_filter = ("status", "is_wholesale")
    search_fields = ("reference", "full_name", "phone")
    inlines = [OrderItemInline]


@admin.register(CallbackRequest)
class CallbackRequestAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "product_interest", "is_contacted", "created_at")
    list_filter = ("is_contacted",)


@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ("product", "author_name", "rating", "is_approved", "created_at")


@admin.register(SeoRedirect)
class SeoRedirectAdmin(admin.ModelAdmin):
    list_display = ("old_path", "new_path", "is_active")
