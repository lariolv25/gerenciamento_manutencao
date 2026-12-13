"""Casos de uso independentes de views e Django ORM."""
from datetime import date
from .domain import (
    Atendimento, DadosInvalidos, PRIORIDADES, CATEGORIAS,
    ESTADO_CONCLUIDO, ESTADO_EM_EXECUCAO, ESTADO_CANCELADO,
)
from .ports import RepositorioAtendimento
from apps.priorizacao.policies import PoliticaPrioridade, ServicoDePriorizacao


class ServicoAtendimentos:
    def __init__(self, repositorio: RepositorioAtendimento, politica: PoliticaPrioridade):
        self.repositorio = repositorio
        self.priorizacao = ServicoDePriorizacao(politica)

    def registrar(self, nome_cliente: str, descricao: str, prioridade: str = "MEDIA",
                 prazo_previsto: date | None = None, categoria: str = "GERAL") -> Atendimento:
        nome_cliente, descricao = nome_cliente.strip(), descricao.strip()
        if not nome_cliente or not descricao:
            raise DadosInvalidos("Informe o nome fictício do cliente e a descrição do serviço.")
        if prioridade not in PRIORIDADES:
            raise DadosInvalidos("Prioridade inválida.")
        # O formulário antigo não envia categoria: GERAL preserva a compatibilidade.
        categoria = categoria or "GERAL"
        if categoria not in CATEGORIAS:
            raise DadosInvalidos("Categoria inválida.")
        return self.repositorio.salvar(Atendimento(
            nome_cliente=nome_cliente,
            descricao=descricao,
            prioridade=prioridade,
            prazo_previsto=prazo_previsto,
            categoria=categoria,
        ))

    def listar_por_prioridade(self) -> list[Atendimento]:
        return self.priorizacao.ordenar(self.repositorio.listar())

    def obter_por_id(self, atendimento_id: int) -> Atendimento | None:
        return self.repositorio.obter_por_id(atendimento_id)

    def alterar_prioridade(self, atendimento_id: int, nova_prioridade: str) -> Atendimento:
        if nova_prioridade not in PRIORIDADES:
            raise DadosInvalidos("Prioridade inválida.")
        atendimento = self.repositorio.atualizar_prioridade(atendimento_id, nova_prioridade)
        if atendimento is None:
            raise LookupError("Atendimento não encontrado.")
        return atendimento

    def alterar_prazo(self, atendimento_id: int, novo_prazo: date | None) -> Atendimento:
        """Atualiza somente o prazo previsto, sem alterar a data de conclusão."""
        if novo_prazo is not None and not isinstance(novo_prazo, date):
            raise DadosInvalidos("Informe uma data válida.")
        atualizado = self.repositorio.atualizar_prazo(atendimento_id, novo_prazo)
        if atualizado is None:
            raise LookupError("Atendimento não encontrado.")
        return atualizado

    def cancelar_atendimento(self, atendimento_id: int) -> Atendimento:
        """Cancela sem apagar o histórico; apenas serviços pendentes podem ser cancelados."""
        atendimento = self.obter_por_id(atendimento_id)
        if atendimento is None:
            raise LookupError("Atendimento não encontrado.")
        if atendimento.estado == ESTADO_CONCLUIDO:
            raise DadosInvalidos("Um atendimento concluído não pode ser cancelado.")
        if atendimento.estado == ESTADO_CANCELADO:
            raise DadosInvalidos("O atendimento já está cancelado.")
        atualizado = self.repositorio.atualizar_estado(atendimento_id, ESTADO_CANCELADO, None)
        if atualizado is None:
            raise LookupError("Atendimento não encontrado.")
        return atualizado

    def reativar_atendimento(self, atendimento_id: int) -> Atendimento:
        """Retoma atendimento cancelado como EM_EXECUCAO."""
        atendimento = self.obter_por_id(atendimento_id)
        if atendimento is None:
            raise LookupError("Atendimento não encontrado.")
        if atendimento.estado != ESTADO_CANCELADO:
            raise DadosInvalidos("Somente atendimentos cancelados podem ser reativados.")
        atualizado = self.repositorio.atualizar_estado(atendimento_id, ESTADO_EM_EXECUCAO, None)
        if atualizado is None:
            raise LookupError("Atendimento não encontrado.")
        return atualizado

    def concluir_atendimento(self, atendimento_id: int, hoje: date | None = None) -> Atendimento:
        """M01: conclui e registra a data, sem modificar a data se já concluído."""
        atendimento = self.obter_por_id(atendimento_id)
        if atendimento is None:
            raise LookupError("Atendimento não encontrado.")
        if atendimento.estado == ESTADO_CANCELADO:
            raise DadosInvalidos("Um atendimento cancelado não pode ser concluído; reative-o primeiro.")
        if atendimento.estado == ESTADO_CONCLUIDO:
            raise DadosInvalidos("O atendimento já está concluído.")
        atualizado = self.repositorio.atualizar_estado(
            atendimento_id, ESTADO_CONCLUIDO, hoje if hoje is not None else date.today()
        )
        if atualizado is None:
            raise LookupError("Atendimento não encontrado.")
        return atualizado

    def reabrir_atendimento(self, atendimento_id: int) -> Atendimento:
        """M01: volta a EM_EXECUCAO e apaga a antiga data de conclusão."""
        atendimento = self.obter_por_id(atendimento_id)
        if atendimento is None:
            raise LookupError("Atendimento não encontrado.")
        if atendimento.estado != ESTADO_CONCLUIDO:
            raise DadosInvalidos("Somente atendimentos concluídos podem ser reabertos.")
        atualizado = self.repositorio.atualizar_estado(
            atendimento_id, ESTADO_EM_EXECUCAO, None
        )
        if atualizado is None:
            raise LookupError("Atendimento não encontrado.")
        return atualizado
