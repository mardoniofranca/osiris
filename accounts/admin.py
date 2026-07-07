from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Informações adicionais", {"fields": ("papel",)}),
    )
    list_display = ("username", "email", "first_name", "last_name", "papel", "is_staff")
    list_filter = UserAdmin.list_filter + ("papel",)
