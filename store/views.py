import json
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.core.exceptions import ValidationError

from .forms import CallbackRequestForm, CheckoutForm, ReviewForm, WholesaleInquiryForm
from .models import CallbackRequest, Category, Order, OrderItem, Product, iran_phone_validator


def _published_products():
    return Product.objects.filter(status=Product.STATUS_PUBLISHED).select_related("category")


def _get_cart(request):
    return request.session.get("cart", {})


def _save_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True


def _cart_items_and_total(request):
    cart = _get_cart(request)
    items = []
    total = 0
    if not cart:
        return items, total
    products = {str(p.id): p for p in _published_products().filter(id__in=cart.keys())}
    for pid, qty in list(cart.items()):
        p = products.get(str(pid))
        if not p:
            continue
        q = max(1, int(qty))
        line_total = p.price_toman * q
        total += line_total
        items.append({"product": p, "qty": q, "line_total": line_total})
    return items, total


def home(request):
    if request.method == "POST":
        cb_form = CallbackRequestForm(request.POST)
        if cb_form.is_valid():
            cb_form.save()
            messages.success(request, "درخواست مشاوره شما ثبت شد. کارشناسان آرین استور به‌زودی تماس می‌گیرند.")
            return redirect("store:home")
    else:
        cb_form = CallbackRequestForm()

    categories = (
        Category.objects.filter(products__status=Product.STATUS_PUBLISHED)
        .distinct()
        .order_by("sort_order", "name")
    )
    featured_slugs = [
        "beanie-classic-grey",
        "flatcap-camel",
        "fedora-navy",
        "scarf-merino-plaid",
        "blender-glass-1500",
        "kettle-steel-1800",
        "toaster-retro-2slice",
        "espresso-compact-black",
        "brake-disc-front",
        "headlight-assembly",
        "oil-filter-oneway",
        "shock-absorber-pair",
    ]
    f_map = {p.slug: p for p in _published_products().filter(slug__in=featured_slugs)}
    featured = [f_map[s] for s in featured_slugs if s in f_map]
    if len(featured) < 12:
        featured = list(_published_products().filter(is_featured=True)[:12])
    compare_slugs = [
        "beanie-classic-grey",
        "blender-glass-1500",
        "brake-disc-front",
        "fedora-navy",
        "espresso-compact-black",
        "headlight-assembly",
    ]
    by_slug = {p.slug: p for p in _published_products().filter(slug__in=compare_slugs)}
    compare_items = [by_slug[s] for s in compare_slugs if s in by_slug]
    if len(compare_items) < 6:
        compare_items = list(_published_products().filter(is_featured=True)[:6])

    return render(
        request,
        "store/home.html",
        {
            "categories": categories,
            "featured": featured,
            "compare_items": compare_items,
            "cb_form": cb_form,
        },
    )


def category_list(request):
    categories = (
        Category.objects.filter(products__status=Product.STATUS_PUBLISHED)
        .distinct()
        .order_by("sort_order", "name")
    )
    return render(request, "store/category_list.html", {"categories": categories})


def product_list(request, slug=None):
    qs = _published_products()
    active_category = None
    if slug:
        active_category = get_object_or_404(Category, slug=slug)
        qs = qs.filter(category=active_category)

    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(
            Q(title__icontains=q)
            | Q(brand__icontains=q)
            | Q(short_summary__icontains=q)
            | Q(category__name__icontains=q)
        )

    sort = request.GET.get("sort", "")
    if sort == "price_asc":
        qs = qs.order_by("price_toman")
    elif sort == "price_desc":
        qs = qs.order_by("-price_toman")

    return render(
        request,
        "store/product_list.html",
        {
            "products": qs,
            "categories": Category.objects.all(),
            "active_category": active_category,
            "q": q,
            "sort": sort,
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(_published_products(), slug=slug)
    related = _published_products().filter(category=product.category).exclude(id=product.id)[:4]
    reviews = product.reviews.filter(is_approved=True)

    if request.method == "POST":
        rform = ReviewForm(request.POST)
        if rform.is_valid():
            rev = rform.save(commit=False)
            rev.product = product
            rev.save()
            messages.success(request, "دیدگاه شما با موفقیت ثبت شد.")
            return redirect(product.get_absolute_url())
    else:
        rform = ReviewForm()

    return render(
        request,
        "store/product_detail.html",
        {
            "product": product,
            "related": related,
            "reviews": reviews,
            "rform": rform,
        },
    )


@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(_published_products(), id=product_id)
    if not product.in_stock:
        messages.error(request, "این کالا در حال حاضر ناموجود است.")
        return redirect(product.get_absolute_url())
    qty = max(1, int(request.POST.get("qty", 1) or 1))
    cart = _get_cart(request)
    key = str(product.id)
    cart[key] = min(product.stock_qty, cart.get(key, 0) + qty)
    _save_cart(request, cart)
    messages.success(request, f"«{product.title}» به سبد خرید اضافه شد.")
    return redirect(request.POST.get("next") or "store:cart_view")


@require_POST
def cart_remove(request, product_id):
    cart = _get_cart(request)
    cart.pop(str(product_id), None)
    _save_cart(request, cart)
    messages.info(request, "کالا از سبد خرید حذف شد.")
    return redirect("store:cart_view")


def cart_view(request):
    items, total = _cart_items_and_total(request)
    return render(request, "store/cart.html", {"items": items, "total_toman": total})


@transaction.atomic
def checkout(request):
    items, total = _cart_items_and_total(request)
    if not items:
        messages.error(request, "سبد خرید شما خالی است.")
        return redirect("store:product_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.total_toman = total
            order.save()
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"],
                    quantity=item["qty"],
                    unit_price_toman=item["product"].price_toman,
                )
            _save_cart(request, {})
            return redirect("store:order_pay", reference=order.reference)
    else:
        form = CheckoutForm()

    return render(request, "store/checkout.html", {"form": form, "items": items, "total_toman": total})


@transaction.atomic
def order_pay(request, reference):
    order = get_object_or_404(Order, reference=reference)
    if request.method == "POST" and order.status == Order.STATUS_PENDING:
        for oi in order.items.select_related("product"):
            p = oi.product
            p.stock_qty = max(0, p.stock_qty - oi.quantity)
            p.save(update_fields=["stock_qty"])
        order.status = Order.STATUS_PAID
        order.payment_ref = f"ZP-{order.reference}"
        order.save(update_fields=["status", "payment_ref"])
        messages.success(request, f"پرداخت با موفقیت انجام شد. کد پیگیری شما: {order.reference}")
        return redirect("store:order_track", reference=order.reference)
    return render(request, "store/order_pay.html", {"order": order})


def order_track(request, reference=None):
    ref = (reference or request.GET.get("ref", "")).strip().upper()
    order = Order.objects.filter(reference=ref).prefetch_related("items__product").first() if ref else None
    return render(request, "store/order_track.html", {"order": order, "ref": ref})


def wholesale_portal(request):
    products = _published_products().filter(stock_qty__gt=0)
    if request.method == "POST":
        form = WholesaleInquiryForm(request.POST)
        if form.is_valid():
            p = get_object_or_404(_published_products(), id=form.cleaned_data["product_id"])
            qty = form.cleaned_data["quantity"]
            if qty < p.min_wholesale_qty:
                messages.error(request, f"حداقل سفارش عمده برای این کالا {p.min_wholesale_qty} عدد است.")
            else:
                order = Order.objects.create(
                    full_name=form.cleaned_data["full_name"],
                    phone=form.cleaned_data["phone"],
                    city=form.cleaned_data["city"],
                    address="استعلام همکاری عمده (B2B)",
                    note=form.cleaned_data["note"],
                    is_wholesale=True,
                    total_toman=p.effective_wholesale * qty,
                )
                OrderItem.objects.create(
                    order=order, product=p, quantity=qty, unit_price_toman=p.effective_wholesale
                )
                messages.success(request, f"سفارش عمده شما با کد {order.reference} ثبت شد.")
                return redirect("store:order_track", reference=order.reference)
    else:
        form = WholesaleInquiryForm()

    return render(request, "store/wholesale.html", {"products": products, "form": form})


@require_POST
def api_callback(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        data = request.POST
    phone = (data.get("phone") or "").strip()
    full_name = (data.get("full_name") or "مشتری راهنمای سایت").strip()
    interest = (data.get("product_interest") or "درخواست مشاوره از ویجت راهنما").strip()
    try:
        iran_phone_validator(phone)
    except ValidationError as exc:
        return JsonResponse({"ok": False, "error": exc.message}, status=400)
    cb = CallbackRequest.objects.create(full_name=full_name, phone=phone, product_interest=interest)
    return JsonResponse({"ok": True, "id": cb.id, "message": "شماره شما با موفقیت ثبت شد؛ کارشناسان ما تماس می‌گیرند."})


def purchase_guide(request):
    return render(request, "store/purchase_guide.html")


def sign_in(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("store:home")
    else:
        form = AuthenticationForm(request)
    return render(request, "store/sign_in.html", {"form": form})


def sign_out(request):
    logout(request)
    return redirect("store:home")


def robots_txt(request):
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /cart/",
        "Disallow: /checkout/",
        f"Sitemap: {request.build_absolute_uri('/sitemap.xml')}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def pwa_manifest(request):
    manifest = {
        "name": "هژیر مارکت | ابزارهای زیبایی و مراقبت شخصی",
        "short_name": "هژیر مارکت",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#faf8f5",
        "theme_color": "#155e4b",
        "dir": "rtl",
        "lang": "fa-IR",
    }
    return JsonResponse(manifest, content_type="application/manifest+json; charset=utf-8")
