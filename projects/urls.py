from django.urls import path

from . import views

app_name = "projects"

urlpatterns = [
    path("", views.lista_projetos, name="lista_projetos"),
    path("projeto/<int:pk>/", views.quadro, name="quadro"),
]
