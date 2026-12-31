from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from assets import views

admin.site.site_header = "ZanWeb — Administrasi"
admin.site.site_title = "Administrasi ZanWeb"
admin.site.index_title = "Kelola konten dan aset"

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path(
        "accounts/login/",
        LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path("accounts/logout/", LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/aset/<int:asset_id>/hapus/", views.delete_asset, name="delete_asset"),
    path(
        "media/site/<str:folder>/<path:path>",
        views.site_media_asset,
        name="site_media_asset",
    ),
    path("", views.homepage, name="homepage"),
]
