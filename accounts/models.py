from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    """
    Usuário customizado do sistema.
    O papel aqui é só um valor padrão/exibição; o papel que realmente
    vale para permissões dentro de um time é o de Participacao.papel
    (definido no app teams).
    """

    class Papel(models.TextChoices):
        COORDENADOR = "COORDENADOR", "Coordenador"
        PROGRAMADOR = "PROGRAMADOR", "Programador"

    papel = models.CharField(
        max_length=20,
        choices=Papel.choices,
        default=Papel.PROGRAMADOR,
    )

    def __str__(self):
        return self.get_full_name() or self.username
