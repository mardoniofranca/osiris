from django.db import models

from teams.models import Time


class Projeto(models.Model):
    time = models.ForeignKey(
        Time, on_delete=models.CASCADE, related_name="projetos"
    )
    nome = models.CharField(max_length=150)
    descricao = models.TextField(blank=True)
    prazo = models.DateField(null=True, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.nome


class Lista(models.Model):
    """Uma coluna do quadro kanban (ex.: A fazer, Em progresso, Concluído)."""

    projeto = models.ForeignKey(
        Projeto, on_delete=models.CASCADE, related_name="listas"
    )
    nome = models.CharField(max_length=100)
    ordem = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordem"]

    def __str__(self):
        return f"{self.nome} ({self.projeto})"
