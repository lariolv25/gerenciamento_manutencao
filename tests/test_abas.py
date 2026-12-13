"""Regressão das abas e da retirada da exclusão definitiva."""
from django.test import TestCase
from django.urls import reverse, NoReverseMatch
from apps.atendimentos.domain import Atendimento
from apps.persistencia.adapters import DjangoAtendimentoAdapter
from apps.persistencia.models import AtendimentoModel


class TestesAbas(TestCase):
    def setUp(self):
        repo = DjangoAtendimentoAdapter()
        self.pendente = repo.salvar(Atendimento('Cliente pendente', 'Troca de peça'))
        self.concluido = repo.salvar(Atendimento('Cliente concluído', 'Instalação'))
        repo.atualizar_estado(self.concluido.id, 'CONCLUIDO', None)

    def test_pendentes_nao_mostram_concluidos(self):
        r = self.client.get(reverse('inicio'))
        self.assertContains(r, 'Cliente pendente')
        self.assertNotContains(r, 'Cliente concluído')
        self.assertEqual(r.context['total_pendentes'], 1)

    def test_aba_concluidos_mostra_apenas_concluidos(self):
        r = self.client.get(reverse('inicio') + '?aba=concluidos')
        self.assertContains(r, 'Cliente concluído')
        self.assertNotContains(r, 'Cliente pendente')
        self.assertEqual(r.context['total_concluidos'], 1)

    def test_aba_desconhecida_volta_para_pendentes(self):
        r = self.client.get(reverse('inicio') + '?aba=invalida')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.context['aba_ativa'], 'pendentes')

    def test_reabrir_transfere_de_concluidos_para_pendentes(self):
        r = self.client.post(reverse('reabrir_atendimento', args=[self.concluido.id]))
        self.assertEqual(r.status_code, 302)
        self.assertContains(self.client.get(reverse('inicio')), 'Cliente concluído')
        self.assertNotContains(self.client.get(reverse('inicio') + '?aba=concluidos'), 'Cliente concluído')

    def test_exclusao_definitiva_nao_tem_rota(self):
        with self.assertRaises(NoReverseMatch):
            reverse('excluir_atendimento', args=[self.pendente.id])
        url = f'/atendimentos/{self.pendente.id}/excluir/'
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.post(url).status_code, 404)
        self.assertTrue(AtendimentoModel.objects.filter(pk=self.pendente.id).exists())

    def test_todas_abas_nao_oferecem_excluir(self):
        for aba in ('pendentes', 'concluidos', 'cancelados'):
            with self.subTest(aba=aba):
                r = self.client.get(reverse('inicio') + '?aba=' + aba)
                self.assertNotContains(r, 'Excluir serviço')
                self.assertNotContains(r, 'excluir_atendimento')
