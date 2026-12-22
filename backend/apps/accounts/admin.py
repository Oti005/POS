from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import AdminUserCreationForm, UserChangeForm

from .models import User


class AddForm(AdminUserCreationForm):
    class Meta:
        model = User
        fields = ("email", "full_name")


class EditForm(UserChangeForm):
    class Meta:
        model = User
        fields = "__all__"


@admin.register(User)
class AccountAdmin(UserAdmin):
    add_form = AddForm
    form = EditForm
    ordering = ("email",)
    list_display = ("email", "full_name", "role", "is_active")
    list_filter = ("role", "is_active")
    search_fields = ("email", "full_name")
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Profile", {"fields": ("full_name", "phone", "role")}),
        ("Access", {"fields": ("is_active", "is_staff", "is_superuser",
                               "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {"fields": ("email", "full_name", "role",
                           "usable_password", "password1", "password2")}),
    )