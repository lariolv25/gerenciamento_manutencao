"""Contrato de persistência independente do Django ORM (ADR-005)."""
from datetime import date
from typing import Protocol
from .domain import Atendimento


class RepositorioAtendimento(Protocol):
    def salvar(self, atendimento: Atendimento) -> Atendimento: ...

    def listar(self) -> list[Atendimento]: ...

    def obter_por_id(self, atendimento_id: int) -> Atendimento | None: ...

    def atualizar_prioridade(self, atendimento_id: int, nova_prioridade: str) -> Atendimento | None: ...

    def atualizar_estado(self, atendimento_id: int, estado: str,
                        concluido_em: date | None) -> Atendimento | None: ...
