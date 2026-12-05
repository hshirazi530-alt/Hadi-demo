from django.urls import path
from . import views

app_name = "sub_vault"

urlpatterns = [
    path("", views.plans_view, name="plans"),
    path("subscribe/<slug:slug>/", views.subscribe_submit, name="subscribe_submit"),
    path("download/<slug:slug>/", views.download_asset, name="download_asset"),
]
