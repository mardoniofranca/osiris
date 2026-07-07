from django.contrib import admin

from .models import Participacao, Time


class ParticipacaoInline(admin.TabularInline):
    model = Participacao
    extra = 1


@admin.register(Time)
class TimeAdmin(admin.ModelAdmin):
    list_display = ("nome", "criado_em")
    search_fields = ("nome",)
    inlines = [ParticipacaoInline]


@admin.register(Participacao)
class ParticipacaoAdmin(admin.ModelAdmin):
    list_display = ("usuario", "time", "papel", "entrou_em")
    list_filter = ("papel", "time")
    search_fields = ("usuario__username", "time__nome")
