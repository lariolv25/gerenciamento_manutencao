"""Casos de uso independentes de views e Django ORM."""
from datetime import date
from .domain import Atendimento, DadosInvalidos, PRIORIDADES
from .ports import RepositorioAtendimento
from apps.priorizacao.policies import PoliticaPrioridade, ServicoDePriorizacao


class ServicoAtendimentos:
    def __init__(self, repositorio: RepositorioAtendimento, politica: PoliticaPrioridade):
        self.repositorio = repositorio
        self.priorizacao = ServicoDePriorizacao(politica)

    def registrar(self, nome_cliente: str, descricao: str, prioridade: str = "MEDIA", prazo_previsto: date | None = None) -> Atendimento:
        nome_cliente, descricao = nome_cliente.strip(), descricao.strip()
        if not nome_cliente or not descricao:
            raise DadosInvalidos("Informe o nome fictício do cliente e a descrição do serviço.")
        if prioridade not in PRIORIDADES:
            raise DadosInvalidos("Prioridade inválida.")
        return self.repositorio.salvar(Atendimento(
            nome_cliente=nome_cliente,
            descricao=descricao,
            prioridade=prioridade,
            prazo_previsto=prazo_previsto,
        ))

    def listar_por_prioridade(self) -> list[Atendimento]:
        return self.priorizacao.ordenar(self.repositorio.listar())

    def obter_por_id(self, atendimento_id: int) -> Atendimento | None:
        return self.repositorio.obter_por_id(atendimento_id)

    def alterar_prioridade(self, atendimento_id: int, nova_prioridade: str) -> Atendimento:
        """Permite revisão manual; não aplica pesos de risco/tempo ainda não validados."""
        if nova_prioridade not in PRIORIDADES:
            raise DadosInvalidos("Prioridade inválida.")
        atendimento = self.repositorio.atualizar_prioridade(atendimento_id, nova_prioridade)
        if atendimento is None:
            raise LookupError("Atendimento não encontrado.")
        return atendimento
