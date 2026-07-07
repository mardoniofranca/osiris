function getCookie(nome) {
    const valor = document.cookie
        .split("; ")
        .find((linha) => linha.startsWith(nome + "="));
    return valor ? decodeURIComponent(valor.split("=")[1]) : null;
}

function moverTarefa(tarefaId, listaId, ordem) {
    fetch(`/tarefa/${tarefaId}/mover/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCookie("csrftoken"),
        },
        body: JSON.stringify({ lista_id: listaId, ordem: ordem }),
    }).then((resposta) => {
        if (!resposta.ok) {
            alert("Não foi possível mover a tarefa. Recarregue a página.");
        }
    });
}

function iniciarQuadro() {
    document.querySelectorAll(".cards").forEach((coluna) => {
        new Sortable(coluna, {
            group: "tarefas",
            animation: 150,
            onEnd: (evento) => {
                const tarefaId = evento.item.dataset.tarefaId;
                const novaListaId = evento.to.dataset.listaId;
                const novaOrdem = evento.newIndex;
                moverTarefa(tarefaId, novaListaId, novaOrdem);
            },
        });
    });
}
