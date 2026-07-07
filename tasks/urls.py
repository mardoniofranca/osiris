from django.urls import path

from . import views

app_name = "tasks"

urlpatterns = [
    path("tarefa/<int:pk>/mover/", views.mover_tarefa, name="mover_tarefa"),
]
