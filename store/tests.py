import json
from django.test import TestCase
from django.urls import reverse
from store.models import CallbackRequest, Category, Order, Product, SeoRedirect, SiteConfig


class CleanStoreTests(TestCase):
    def setUp(self):
        SiteConfig.objects.create(brand_name="هژیر مارکت")
        self.cat = Category.objects.create(name="لوازم شخصی", slug="personal-care")
        self.pub = Product.objects.create(
            category=self.cat,
            title="اپیلیدی شارژی VGR V-760",
            slug="vgr-v-760-epilator",
            sku="HM-15857",
            price_toman=2800000,
            wholesale_price_toman=2250000,
            min_wholesale_qty=5,
            stock_qty=10,
            status=Product.STATUS_PUBLISHED,
        )
        self.draft = Product.objects.create(
            category=self.cat,
            title="کالای تایید نشده درایو",
            slug="draft-unverified",
            sku="SKU-DRF",
            price_toman=0,
            status=Product.STATUS_DRAFT,
        )

    def test_draft_products_hidden_everywhere(self):
        home_resp = self.client.get(reverse("store:home"))
        self.assertEqual(home_resp.status_code, 200)
        self.assertNotContains(home_resp, "کالای تایید نشده درایو")

        detail_404 = self.client.get(reverse("store:product_detail", kwargs={"slug": "draft-unverified"}))
        self.assertEqual(detail_404.status_code, 404)

    def test_cart_checkout_and_payment(self):
        self.client.post(reverse("store:cart_add", kwargs={"product_id": self.pub.id}), {"qty": 2})
        resp = self.client.post(
            reverse("store:checkout"),
            {"full_name": "سارا احمدی", "phone": "09186555100", "city": "تهران", "address": "خیابان ولیعصر"},
        )
        self.assertEqual(resp.status_code, 302)
        order = Order.objects.first()
        self.assertEqual(order.total_toman, 5600000)

        pay_resp = self.client.post(reverse("store:order_pay", kwargs={"reference": order.reference}))
        self.assertEqual(pay_resp.status_code, 302)
        order.refresh_from_db()
        self.assertEqual(order.status, Order.STATUS_PAID)

    def test_callback_form_and_widget_api(self):
        resp = self.client.post(
            reverse("store:home"),
            {"full_name": "علی رضایی", "phone": "+989186555100", "product_interest": "ماشین اصلاح"},
        )
        self.assertEqual(resp.status_code, 302)

        api_resp = self.client.post(
            reverse("store:api_callback"),
            data=json.dumps({"phone": "09186555100"}),
            content_type="application/json",
        )
        self.assertEqual(api_resp.status_code, 200)
        self.assertEqual(CallbackRequest.objects.count(), 2)

    def test_301_seo_redirect_category_search_and_sitemap(self):
        SeoRedirect.objects.create(old_path="/product/drive15857/", new_path="/product/vgr-v-760-epilator/")
        r = self.client.get("/product/drive15857/")
        self.assertEqual(r.status_code, 301)
        self.assertEqual(r["Location"], "/product/vgr-v-760-epilator/")

        self.assertEqual(self.client.get("/category/").status_code, 200)
        self.assertEqual(self.client.get("/search/?q=VGR").status_code, 200)

        sm = self.client.get("/sitemap.xml")
        self.assertEqual(sm.status_code, 200)
        self.assertContains(sm, "vgr-v-760-epilator")
        self.assertNotContains(sm, "draft-unverified")
