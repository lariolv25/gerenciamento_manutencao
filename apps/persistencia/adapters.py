"""Adapter: traduz objetos de domínio para o Django ORM e vice-versa."""
from datetime import date
from apps.atendimentos.domain import Atendimento
from .models import AtendimentoModel


def _para_dominio(registro: AtendimentoModel) -> Atendimento:
    return Atendimento(
        id=registro.pk,
        nome_cliente=registro.nome_cliente,
        descricao=registro.descricao,
        prioridade=registro.prioridade,
        categoria=registro.categoria,
        estado=registro.estado,
        prazo_previsto=registro.prazo_previsto,
        concluido_em=registro.concluido_em,
    )


class DjangoAtendimentoAdapter:
    def salvar(self, atendimento: Atendimento) -> Atendimento:
        registro = AtendimentoModel.objects.create(
            nome_cliente=atendimento.nome_cliente,
            descricao=atendimento.descricao,
            prioridade=atendimento.prioridade,
            categoria=atendimento.categoria,
            estado=atendimento.estado,
            prazo_previsto=atendimento.prazo_previsto,
            concluido_em=atendimento.concluido_em,
        )
        return _para_dominio(registro)

    def listar(self) -> list[Atendimento]:
        return [_para_dominio(r) for r in AtendimentoModel.objects.all()]

    def obter_por_id(self, atendimento_id: int) -> Atendimento | None:
        registro = AtendimentoModel.objects.filter(pk=atendimento_id).first()
        return _para_dominio(registro) if registro is not None else None

    def atualizar_prioridade(self, atendimento_id: int, nova_prioridade: str) -> Atendimento | None:
        registros = AtendimentoModel.objects.filter(pk=atendimento_id)
        if not registros.update(prioridade=nova_prioridade):
            return None
        return _para_dominio(registros.get())

    def atualizar_prazo(self, atendimento_id: int, novo_prazo: date | None) -> Atendimento | None:
        registros = AtendimentoModel.objects.filter(pk=atendimento_id)
        if not registros.update(prazo_previsto=novo_prazo):
            return None
        return _para_dominio(registros.get())

    def atualizar_estado(self, atendimento_id: int, estado: str,
                        concluido_em: date | None) -> Atendimento | None:
        registros = AtendimentoModel.objects.filter(pk=atendimento_id)
        if not registros.update(estado=estado, concluido_em=concluido_em):
            return None
        return _para_dominio(registros.get())
