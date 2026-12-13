from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("atendimentos/novo/", views.novo_atendimento, name="novo_atendimento"),
    path("atendimentos/<int:atendimento_id>/prioridade/", views.editar_prioridade, name="editar_prioridade"),
    path("atendimentos/<int:atendimento_id>/concluir/", views.concluir_atendimento, name="concluir_atendimento"),
    path("atendimentos/<int:atendimento_id>/reabrir/", views.reabrir_atendimento, name="reabrir_atendimento"),
]
