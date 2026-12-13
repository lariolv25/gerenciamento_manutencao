"""Objetos de domínio, independentes do framework e do banco de dados."""
from dataclasses import dataclass
from datetime import date

PRIORIDADES = ("ALTA", "MEDIA", "BAIXA")
CATEGORIAS = ("EMERGENCIAL", "CORRETIVA", "PREVENTIVA", "GERAL")
ESTADO_INICIAL = "SOLICITADO"
ESTADO_CONCLUIDO = "CONCLUIDO"
ESTADO_CANCELADO = "CANCELADO"
ESTADO_EM_EXECUCAO = "EM_EXECUCAO"


@dataclass(frozen=True)
class Atendimento:
    nome_cliente: str
    descricao: str
    prioridade: str = "MEDIA"
    prazo_previsto: date | None = None
    estado: str = ESTADO_INICIAL
    id: int | None = None
    # Novos campos ao final para manter compatibilidade com chamadas posicionais.
    categoria: str = "GERAL"
    concluido_em: date | None = None


class DadosInvalidos(ValueError):
    """Dados insuficientes ou incoerentes para o atendimento."""
