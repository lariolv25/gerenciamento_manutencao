"""Regressão das operações de cancelamento e da terceira aba."""
from django.test import TestCase, Client
from django.urls import reverse
from apps.atendimentos.domain import Atendimento, DadosInvalidos
from apps.atendimentos.services import ServicoAtendimentos
from apps.persistencia.adapters import DjangoAtendimentoAdapter
from apps.persistencia.models import AtendimentoModel
from apps.priorizacao.policies import PrioridadePorCategoria


class TestesCancelados(TestCase):
    def setUp(self):
        self.repositorio = DjangoAtendimentoAdapter()
        self.servico = ServicoAtendimentos(self.repositorio, PrioridadePorCategoria())
        self.pendente = self.repositorio.salvar(Atendimento('Cliente pendente', 'Serviço pendente'))
        self.concluido = self.repositorio.salvar(Atendimento('Cliente concluído', 'Serviço concluído'))
        self.repositorio.atualizar_estado(self.concluido.id, 'CONCLUIDO', None)

    def test_get_confirmacao_nao_cancela(self):
        url = reverse('cancelar_atendimento', args=[self.pendente.id])
        r = self.client.get(url)
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Confirmar cancelamento')
        self.assertEqual(AtendimentoModel.objects.get(pk=self.pendente.id).estado, 'SOLICITADO')

    def test_post_cancela_e_coloca_somente_na_aba_cancelados(self):
        url = reverse('cancelar_atendimento', args=[self.pendente.id])
        r = self.client.post(url)
        self.assertRedirects(r, reverse('inicio') + '?aba=cancelados')
        p = self.client.get(reverse('inicio') + '?aba=pendentes')
        c = self.client.get(reverse('inicio') + '?aba=cancelados')
        self.assertNotContains(p, 'Cliente pendente')
        self.assertContains(c, 'Cliente pendente')
        self.assertEqual(c.context['total_cancelados'], 1)
        self.assertEqual(c.context['total_pendentes'], 0)
        self.assertEqual(c.context['total_concluidos'], 1)

    def test_cancelamento_preserva_registro_e_prazo(self):
        from datetime import date
        self.repositorio.atualizar_prazo(self.pendente.id, date(2027, 1, 10))
        self.servico.cancelar_atendimento(self.pendente.id)
        registro = AtendimentoModel.objects.get(pk=self.pendente.id)
        self.assertEqual(registro.nome_cliente, 'Cliente pendente')
        self.assertEqual(registro.prazo_previsto, date(2027, 1, 10))
        self.assertEqual(registro.estado, 'CANCELADO')
        self.assertIsNone(registro.concluido_em)

    def test_nao_permite_cancelar_concluido(self):
        with self.assertRaises(DadosInvalidos):
            self.servico.cancelar_atendimento(self.concluido.id)

    def test_nao_permite_cancelar_duas_vezes(self):
        self.servico.cancelar_atendimento(self.pendente.id)
        with self.assertRaises(DadosInvalidos):
            self.servico.cancelar_atendimento(self.pendente.id)

    def test_nao_permite_concluir_cancelado(self):
        self.servico.cancelar_atendimento(self.pendente.id)
        with self.assertRaises(DadosInvalidos):
            self.servico.concluir_atendimento(self.pendente.id)

    def test_reativar_move_novamente_para_pendentes(self):
        self.servico.cancelar_atendimento(self.pendente.id)
        r = self.client.post(reverse('reativar_atendimento', args=[self.pendente.id]))
        self.assertRedirects(r, reverse('inicio') + '?aba=pendentes')
        self.assertEqual(AtendimentoModel.objects.get(pk=self.pendente.id).estado, 'EM_EXECUCAO')
        p = self.client.get(reverse('inicio'))
        c = self.client.get(reverse('inicio') + '?aba=cancelados')
        self.assertContains(p, 'Cliente pendente')
        self.assertNotContains(c, 'Cliente pendente')

    def test_retirada_sem_csrf_e_bloqueada(self):
        cliente = Client(enforce_csrf_checks=True)
        r = cliente.post(reverse('cancelar_atendimento', args=[self.pendente.id]))
        self.assertEqual(r.status_code, 403)
        self.assertEqual(AtendimentoModel.objects.get(pk=self.pendente.id).estado, 'SOLICITADO')

    def test_cancelar_servico_inexistente_retorna_404(self):
        r = self.client.post(reverse('cancelar_atendimento', args=[987654]))
        self.assertEqual(r.status_code, 404)

    def test_cancelado_permanece_no_banco_e_exclusao_nao_existe(self):
        from django.urls import NoReverseMatch
        self.servico.cancelar_atendimento(self.pendente.id)
        with self.assertRaises(NoReverseMatch):
            reverse('excluir_atendimento', args=[self.pendente.id])
        self.assertTrue(AtendimentoModel.objects.filter(pk=self.pendente.id, estado='CANCELADO').exists())
        self.assertNotContains(self.client.get(reverse('inicio') + '?aba=cancelados'), 'Excluir serviço')
