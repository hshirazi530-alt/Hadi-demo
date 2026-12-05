from .models import Category, SiteConfig


def store_globals(request):
    site = SiteConfig.objects.first()
    cart = request.session.get("cart", {})
    cart_count = sum(int(qty) for qty in cart.values()) if isinstance(cart, dict) else 0
    nav_categories = Category.objects.all()[:8]
    return {
        "site": site,
        "cart_count": cart_count,
        "nav_categories": nav_categories,
    }
