import unittest
from dataclasses import replace
from apps.atendimentos.domain import Atendimento, DadosInvalidos
from apps.atendimentos.services import ServicoAtendimentos
from apps.priorizacao.policies import PrioridadeManual


class RepositorioFalso:
    def __init__(self):
        self.itens = []

    def salvar(self, atendimento):
        gravado = Atendimento(atendimento.nome_cliente, atendimento.descricao, atendimento.prioridade, atendimento.prazo_previsto, atendimento.estado, id=len(self.itens) + 1)
        self.itens.append(gravado)
        return gravado

    def listar(self):
        return list(self.itens)

    def obter_por_id(self, atendimento_id):
        return next((a for a in self.itens if a.id == atendimento_id), None)

    def atualizar_prioridade(self, atendimento_id, nova_prioridade):
        for posicao, atendimento in enumerate(self.itens):
            if atendimento.id == atendimento_id:
                atualizado = replace(atendimento, prioridade=nova_prioridade)
                self.itens[posicao] = atualizado
                return atualizado
        return None


class TesteServicosSemBanco(unittest.TestCase):
    def setUp(self):
        self.servico = ServicoAtendimentos(RepositorioFalso(), PrioridadeManual())

    def test_registra_atendimento(self):
        resultado = self.servico.registrar(" Cliente exemplo ", " Trocar peça ", "ALTA")
        self.assertEqual(resultado.nome_cliente, "Cliente exemplo")
        self.assertEqual(resultado.estado, "SOLICITADO")

    def test_recusa_prioridade_invalida(self):
        with self.assertRaises(DadosInvalidos):
            self.servico.registrar("Cliente", "Serviço", "URGENTISSIMA")

    def test_recusa_nome_vazio(self):
        with self.assertRaises(DadosInvalidos):
            self.servico.registrar(" ", "Serviço", "MEDIA")

    def test_revisar_prioridade_do_atendimento(self):
        cadastrado = self.servico.registrar("Cliente Fictício", "Serviço", "BAIXA")
        alterado = self.servico.alterar_prioridade(cadastrado.id, "ALTA")
        self.assertEqual(alterado.prioridade, "ALTA")
        self.assertEqual(self.servico.listar_por_prioridade()[0].prioridade, "ALTA")

    def test_revisao_de_prioridade_invalida_e_rejeitada(self):
        cadastrado = self.servico.registrar("Cliente Fictício", "Serviço", "BAIXA")
        with self.assertRaises(DadosInvalidos):
            self.servico.alterar_prioridade(cadastrado.id, "URGENTISSIMA")
        self.assertEqual(self.servico.listar_por_prioridade()[0].prioridade, "BAIXA")
