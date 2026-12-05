import tempfile
from decimal import Decimal
from pathlib import Path
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from .models import DigitalAsset, SubscriptionPlan, UserSubscription


class StoreSubscriptionVaultTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user("member1", "m1@example.com", "pass12345")
        self.plan = SubscriptionPlan.objects.create(
            name="VIP Monthly",
            slug="vip-monthly",
            price_usdt=Decimal("15.00"),
            price_toman=1250000,
            duration_days=30,
        )

    def test_subscription_gate_and_download_flow(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            with override_settings(MEDIA_ROOT=Path(tmpdir)):
                asset = DigitalAsset.objects.create(
                    title="Catalog Price List",
                    slug="catalog-price-list",
                    required_plan=self.plan,
                    file=SimpleUploadedFile("catalog.txt", b"hazhirmarket-vip-data"),
                    is_published=True,
                )
                self.client.force_login(self.user)

                # Before subscription -> 403
                r1 = self.client.get(f"/subscriptions/download/{asset.slug}/")
                self.assertEqual(r1.status_code, 403)

                # Submit TxID
                r2 = self.client.post(
                    f"/subscriptions/subscribe/{self.plan.slug}/",
                    {"payment_method": "USDT (BEP-20)", "tx_reference": "0x999888777666555"},
                )
                self.assertEqual(r2.status_code, 302)
                sub = UserSubscription.objects.get(user=self.user, plan=self.plan)
                self.assertFalse(sub.is_valid)

                # Activate from admin
                sub.activate()
                self.assertTrue(sub.is_valid)

                # Allowed now -> 200
                r3 = self.client.get(f"/subscriptions/download/{asset.slug}/")
                self.assertEqual(r3.status_code, 200)
                asset.refresh_from_db()
                self.assertEqual(asset.download_count, 1)
