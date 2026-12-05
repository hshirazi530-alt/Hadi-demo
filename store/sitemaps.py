from django.contrib.sitemaps import Sitemap
from .models import Category, Product


class CategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return Category.objects.all()


class ProductSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9

    def items(self):
        return Product.objects.filter(status=Product.STATUS_PUBLISHED)

    def lastmod(self, obj):
        return obj.updated_at
