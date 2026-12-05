from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import F
from django.http import FileResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import DigitalAsset, SubscriptionPlan, UserSubscription


def plans_view(request):
    plans = SubscriptionPlan.objects.filter(is_active=True)
    assets = DigitalAsset.objects.filter(is_published=True)
    user_subs = []
    has_active = False
    if request.user.is_authenticated:
        user_subs = UserSubscription.objects.filter(user=request.user).select_related("plan")
        has_active = user_subs.filter(
            status=UserSubscription.Status.ACTIVE,
            expires_at__gt=timezone.now(),
        ).exists()
    return render(
        request,
        "sub_vault/plans.html",
        {
            "plans": plans,
            "assets": assets,
            "user_subs": user_subs,
            "has_active": has_active,
        },
    )


@login_required
@require_POST
def subscribe_submit(request, slug):
    plan = get_object_or_404(SubscriptionPlan, slug=slug, is_active=True)
    tx_ref = (request.POST.get("tx_reference") or "").strip()
    method = (request.POST.get("payment_method") or "USDT (BEP-20)").strip()
    if len(tx_ref) < 6:
        messages.error(request, "لطفاً کد پیگیری یا هش تراکنش (TxID) معتبر وارد کنید.")
        return redirect("sub_vault:plans")

    UserSubscription.objects.create(
        user=request.user,
        plan=plan,
        payment_method=method[:50],
        tx_reference=tx_ref[:160],
        status=UserSubscription.Status.PENDING,
    )
    messages.success(request, f"درخواست اشتراک «{plan.name}» ثبت شد و پس از تأیید تراکنش فعال می‌شود.")
    return redirect("sub_vault:plans")


@login_required
def download_asset(request, slug):
    asset = get_object_or_404(DigitalAsset, slug=slug, is_published=True)
    qs = UserSubscription.objects.filter(
        user=request.user,
        status=UserSubscription.Status.ACTIVE,
        expires_at__gt=timezone.now(),
    )
    if asset.required_plan_id:
        qs = qs.filter(plan_id=asset.required_plan_id)

    if not qs.exists():
        return HttpResponseForbidden("برای دانلود این فایل، اشتراک فعال مورد نیاز است.")

    DigitalAsset.objects.filter(pk=asset.pk).update(download_count=F("download_count") + 1)
    return FileResponse(asset.file.open("rb"), as_attachment=True, filename=asset.file.name.split("/")[-1])
