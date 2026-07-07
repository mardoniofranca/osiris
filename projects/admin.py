from django.contrib import admin

from .models import Lista, Projeto


class ListaInline(admin.TabularInline):
    model = Lista
    extra = 1


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ("nome", "time", "prazo", "criado_em")
    list_filter = ("time",)
    search_fields = ("nome",)
    inlines = [ListaInline]


@admin.register(Lista)
class ListaAdmin(admin.ModelAdmin):
    list_display = ("nome", "projeto", "ordem")
    list_filter = ("projeto",)
