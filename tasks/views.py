import json

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST

from projects.models import Lista

from .models import Tarefa


@login_required
@require_POST
def mover_tarefa(request, pk):
    """
    Endpoint chamado via fetch() pelo JS do quadro (Sortable.js) quando um
    card é arrastado. Recebe a nova lista e a nova ordem da tarefa.
    """
    tarefa = get_object_or_404(Tarefa, pk=pk)

    try:
        dados = json.loads(request.body)
        nova_lista_id = dados["lista_id"]
        nova_ordem = int(dados.get("ordem", 0))
    except (KeyError, ValueError, json.JSONDecodeError):
        return HttpResponseBadRequest("Payload inválido")

    nova_lista = get_object_or_404(
        Lista, pk=nova_lista_id, projeto=tarefa.lista.projeto
    )

    tarefa.lista = nova_lista
    tarefa.ordem = nova_ordem
    tarefa.save(update_fields=["lista", "ordem"])

    return HttpResponse(status=204)
