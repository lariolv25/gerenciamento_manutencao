"""Políticas Strategy sem dependência de Django ou banco."""
from typing import Protocol, TypeVar


class ItemPriorizavel(Protocol):
    @property
    def prioridade(self) -> str: ...

    @property
    def id(self) -> int | None: ...


class ItemCategorizavel(ItemPriorizavel, Protocol):
    @property
    def categoria(self) -> str: ...


T = TypeVar("T", bound=ItemPriorizavel)


class PoliticaPrioridade(Protocol):
    def chave_ordenacao(self, atendimento: ItemPriorizavel) -> tuple[int, ...]: ...


class PrioridadeManual:
    """Política original, mantida para comparação do padrão Strategy."""
    ORDEM = {"ALTA": 0, "MEDIA": 1, "BAIXA": 2}

    def chave_ordenacao(self, atendimento: ItemPriorizavel) -> tuple[int, ...]:
        return (self.ORDEM[atendimento.prioridade], atendimento.id or 0)


class PrioridadePorCategoria:
    """Proposta de mudança do catálogo: categoria > prioridade manual > ID.

    Regra provisória de demonstração, pendente de validação com cliente.
    A categoria EMERGENCIAL tem precedência sobre CORRETIVA,
    PREVENTIVA e GERAL. Dentro da mesma categoria usa ALTA/MEDIA/BAIXA.
    """
    ORDEM_CATEGORIA = {
        "EMERGENCIAL": 0,
        "CORRETIVA": 1,
        "PREVENTIVA": 2,
        "GERAL": 3,
    }

    def chave_ordenacao(self, atendimento: ItemCategorizavel) -> tuple[int, ...]:
        categoria = getattr(atendimento, "categoria", "GERAL")
        return (
            self.ORDEM_CATEGORIA.get(categoria, self.ORDEM_CATEGORIA["GERAL"]),
            PrioridadeManual.ORDEM[atendimento.prioridade],
            atendimento.id or 0,
        )


class ServicoDePriorizacao:
    def __init__(self, politica: PoliticaPrioridade):
        self.politica = politica

    def ordenar(self, atendimentos: list[T]) -> list[T]:
        return sorted(atendimentos, key=self.politica.chave_ordenacao)
