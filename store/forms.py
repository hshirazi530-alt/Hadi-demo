from django import forms
from .models import CallbackRequest, Order, ProductReview, iran_phone_validator


class CallbackRequestForm(forms.ModelForm):
    class Meta:
        model = CallbackRequest
        fields = ["full_name", "phone", "email", "product_interest"]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "نام و نام خانوادگی *"}),
            "phone": forms.TextInput(attrs={"placeholder": "شماره تماس (مثلاً 09186555100) *"}),
            "email": forms.EmailInput(attrs={"placeholder": "ایمیل (اختیاری)"}),
            "product_interest": forms.TextInput(attrs={"placeholder": "چه محصولی مدنظرتان است؟ *"}),
        }


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name", "phone", "city", "address"]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "نام و نام خانوادگی تحویل‌گیرنده *"}),
            "phone": forms.TextInput(attrs={"placeholder": "شماره موبایل * (0918...)"}),
            "city": forms.TextInput(attrs={"placeholder": "استان و شهر * (مثلاً تهران / سنندج)"}),
            "address": forms.Textarea(attrs={"rows": 3, "placeholder": "نشانی دقیق پستی و کد پستی *"}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = ProductReview
        fields = ["author_name", "rating", "comment"]
        widgets = {
            "author_name": forms.TextInput(attrs={"placeholder": "نام شما"}),
            "comment": forms.Textarea(attrs={"rows": 2, "placeholder": "تجربه یا دیدگاه خود درباره این کالا..."}),
        }


class WholesaleInquiryForm(forms.Form):
    product_id = forms.IntegerField(label="کد محصول")
    quantity = forms.IntegerField(min_value=1, label="تعداد درخواستی")
    full_name = forms.CharField(max_length=140, label="نام همکار / فروشگاه")
    phone = forms.CharField(max_length=20, validators=[iran_phone_validator], label="شماره تماس")
    city = forms.CharField(max_length=100, label="شهر")
    note = forms.CharField(required=False, widget=forms.Textarea(attrs={"rows": 2}), label="توضیحات")
