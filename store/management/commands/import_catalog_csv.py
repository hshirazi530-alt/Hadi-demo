import csv
from pathlib import Path
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from io import BytesIO
from PIL import Image

from store.models import Category, Product


class Command(BaseCommand):
    help = "Import products from CSV & local/Drive folder, optimize images to WebP, and save as Draft until approved."

    def add_arguments(self, parser):
        parser.add_argument("csv_path", type=str)
        parser.add_argument("--images-dir", type=str, default="")
        parser.add_argument("--publish", action="store_true", help="Publish immediately (default: draft)")

    def handle(self, *args, **options):
        csv_file = Path(options["csv_path"])
        images_dir = Path(options["images_dir"]) if options["images_dir"] else None
        status = Product.STATUS_PUBLISHED if options["publish"] else Product.STATUS_DRAFT

        imported = 0
        with csv_file.open("r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cat_name = row.get("category", "عمومی").strip()
                cat_slug = slugify(cat_name, allow_unicode=True) or "general"
                cat, _ = Category.objects.get_or_create(
                    slug=cat_slug, defaults={"name": cat_name}
                )

                title = row["title"].strip()
                sku = row["sku"].strip()
                prod_slug = slugify(row.get("slug") or title, allow_unicode=True) or sku.lower()

                product, _ = Product.objects.update_or_create(
                    sku=sku,
                    defaults={
                        "category": cat,
                        "title": title,
                        "slug": prod_slug,
                        "brand": row.get("brand", "").strip(),
                        "short_summary": row.get("summary", "").strip()[:240],
                        "price_toman": int(row.get("price_toman") or 0),
                        "wholesale_price_toman": int(row.get("wholesale_price_toman") or 0),
                        "stock_qty": int(row.get("stock_qty") or 0),
                        "status": status,
                    },
                )

                img_name = row.get("image_file", "").strip()
                if images_dir and img_name:
                    src_img = images_dir / img_name
                    if src_img.exists():
                        with Image.open(src_img) as im:
                            im = im.convert("RGB")
                            im.thumbnail((900, 900))
                            buf = BytesIO()
                            im.save(buf, format="WEBP", quality=82)
                            product.image.save(f"{prod_slug}.webp", ContentFile(buf.getvalue()), save=True)
                imported += 1

        self.stdout.write(self.style.SUCCESS(f"Imported {imported} products (status={status})."))
