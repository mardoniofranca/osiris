from django.conf import settings
from django.db import models

from projects.models import Lista


class Tarefa(models.Model):
    class Status(models.TextChoices):
        A_FAZER = "A_FAZER", "A fazer"
        EM_PROGRESSO = "EM_PROGRESSO", "Em progresso"
        BLOQUEADO = "BLOQUEADO", "Bloqueado"
        CONCLUIDO = "CONCLUIDO", "Concluído"

    class Prioridade(models.TextChoices):
        BAIXA = "BAIXA", "Baixa"
        MEDIA = "MEDIA", "Média"
        ALTA = "ALTA", "Alta"
        URGENTE = "URGENTE", "Urgente"

    lista = models.ForeignKey(
        Lista, on_delete=models.CASCADE, related_name="tarefas"
    )
    responsavel = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="tarefas_responsavel",
    )
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.A_FAZER
    )
    prioridade = models.CharField(
        max_length=20, choices=Prioridade.choices, default=Prioridade.MEDIA
    )
    prazo = models.DateField(null=True, blank=True)
    ordem = models.PositiveIntegerField(default=0)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordem", "-prioridade"]

    def __str__(self):
        return self.titulo


class Comentario(models.Model):
    tarefa = models.ForeignKey(
        Tarefa, on_delete=models.CASCADE, related_name="comentarios"
    )
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comentarios",
    )
    texto = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["criado_em"]

    def __str__(self):
        return f"Comentário de {self.autor} em {self.tarefa}"
