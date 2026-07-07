from django.conf import settings
from django.db import models


class Time(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    membros = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through="Participacao",
        related_name="times",
    )

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Participacao(models.Model):
    """Relação entre um usuário e um time, com o papel dentro desse time."""

    class Papel(models.TextChoices):
        COORDENADOR = "COORDENADOR", "Coordenador"
        PROGRAMADOR = "PROGRAMADOR", "Programador"

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="participacoes",
    )
    time = models.ForeignKey(
        Time, on_delete=models.CASCADE, related_name="participacoes"
    )
    papel = models.CharField(max_length=20, choices=Papel.choices)
    entrou_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("usuario", "time")
        ordering = ["time", "papel"]

    def __str__(self):
        return f"{self.usuario} em {self.time} ({self.get_papel_display()})"
