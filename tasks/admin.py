from django.contrib import admin

from .models import Comentario, Tarefa


class ComentarioInline(admin.TabularInline):
    model = Comentario
    extra = 0
    readonly_fields = ("autor", "criado_em")


@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = (
        "titulo",
        "lista",
        "responsavel",
        "status",
        "prioridade",
        "prazo",
    )
    list_filter = ("status", "prioridade", "lista__projeto")
    search_fields = ("titulo", "descricao")
    inlines = [ComentarioInline]


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ("tarefa", "autor", "criado_em")
    search_fields = ("texto",)
