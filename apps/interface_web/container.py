"""Composição: injeta a política de categoria sem alterar casos de uso."""
from apps.atendimentos.services import ServicoAtendimentos
from apps.persistencia.adapters import DjangoAtendimentoAdapter
from apps.priorizacao.policies import PrioridadePorCategoria


def criar_servico_atendimentos() -> ServicoAtendimentos:
    return ServicoAtendimentos(DjangoAtendimentoAdapter(), PrioridadePorCategoria())
