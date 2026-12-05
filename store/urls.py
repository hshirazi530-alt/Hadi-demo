from django.urls import path, re_path
from . import views

app_name = "store"

urlpatterns = [
    path("", views.home, name="home"),
    path("products/", views.product_list, name="product_list"),
    path("search/", views.product_list, name="search"),
    path("category/", views.category_list, name="category_list"),
    re_path(r"^category/(?P<slug>[^/]+)/$", views.product_list, name="category_detail"),
    re_path(r"^product/(?P<slug>[^/]+)/$", views.product_detail, name="product_detail"),
    path("cart/", views.cart_view, name="cart_view"),
    path("cart/add/<int:product_id>/", views.cart_add, name="cart_add"),
    path("cart/remove/<int:product_id>/", views.cart_remove, name="cart_remove"),
    path("checkout/", views.checkout, name="checkout"),
    path("orders/", views.order_track, name="order_track_search"),
    path("orders/pay/<str:reference>/", views.order_pay, name="order_pay"),
    path("orders/track/<str:reference>/", views.order_track, name="order_track"),
    path("wholesale/", views.wholesale_portal, name="wholesale_portal"),
    path("api/callback/", views.api_callback, name="api_callback"),
    path("purchase_guide/", views.purchase_guide, name="purchase_guide"),
    path("user/sign-in/", views.sign_in, name="sign_in"),
    path("user/sign-out/", views.sign_out, name="sign_out"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("manifest.webmanifest", views.pwa_manifest, name="pwa_manifest"),
]
