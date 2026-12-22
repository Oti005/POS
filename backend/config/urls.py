from django.contrib import admin
from django.urls import include, path
from apps.business.views import BusinessView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.accounts.urls")),
    path("api/business/", BusinessView.as_view()),
]