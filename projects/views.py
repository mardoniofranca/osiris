from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import Projeto


@login_required
def lista_projetos(request):
    """Lista os projetos dos times em que o usuário logado participa."""
    projetos = (
        Projeto.objects.filter(time__membros=request.user)
        .select_related("time")
        .distinct()
    )
    return render(request, "projects/lista.html", {"projetos": projetos})


@login_required
def quadro(request, pk):
    """Exibe o quadro kanban de um projeto: listas (colunas) e suas tarefas."""
    projeto = get_object_or_404(Projeto, pk=pk)
    listas = projeto.listas.prefetch_related("tarefas__responsavel")

    return render(
        request,
        "projects/quadro.html",
        {"projeto": projeto, "listas": listas},
    )
