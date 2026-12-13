"""Edição de prazo previsto: validação, persistência e compatibilidade."""
from datetime import date
from django.test import TestCase
from django.urls import reverse
from apps.atendimentos.domain import Atendimento
from apps.persistencia.adapters import DjangoAtendimentoAdapter
from apps.persistencia.models import AtendimentoModel


class TestesEdicaoPrazo(TestCase):
    def setUp(self):
        self.atendimento = DjangoAtendimentoAdapter().salvar(
            Atendimento("Cliente Teste", "Serviço de teste", prazo_previsto=date(2026, 12, 20))
        )
        self.url = reverse("editar_prazo", args=[self.atendimento.id])

    def test_formulario_exibe_prazo_existente(self):
        resposta = self.client.get(self.url)
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'value="2026-12-20"')

    def test_prazo_pode_ser_alterado(self):
        resposta = self.client.post(self.url, {"prazo_previsto": "2026-12-28"})
        self.assertRedirects(resposta, reverse("inicio"))
        self.assertEqual(AtendimentoModel.objects.get(pk=self.atendimento.id).prazo_previsto, date(2026, 12, 28))

    def test_prazo_pode_ser_removido(self):
        resposta = self.client.post(self.url, {"prazo_previsto": ""})
        self.assertEqual(resposta.status_code, 302)
        self.assertIsNone(AtendimentoModel.objects.get(pk=self.atendimento.id).prazo_previsto)

    def test_data_invalida_nao_altera_prazo(self):
        resposta = self.client.post(self.url, {"prazo_previsto": "2026-02-31"})
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(AtendimentoModel.objects.get(pk=self.atendimento.id).prazo_previsto, date(2026, 12, 20))

    def test_atendimento_inexistente_retorna_404(self):
        self.assertEqual(self.client.get(reverse("editar_prazo", args=[99999])).status_code, 404)

    def test_editar_prazo_nao_modifica_data_de_conclusao(self):
        registro = AtendimentoModel.objects.get(pk=self.atendimento.id)
        registro.estado = "CONCLUIDO"
        registro.concluido_em = date(2026, 12, 13)
        registro.save(update_fields=["estado", "concluido_em"])
        self.client.post(self.url, {"prazo_previsto": "2026-12-28"})
        registro.refresh_from_db()
        self.assertEqual(registro.concluido_em, date(2026, 12, 13))
        self.assertEqual(registro.estado, "CONCLUIDO")

    def test_estado_legivel_na_pagina_inicial(self):
        registro = AtendimentoModel.objects.get(pk=self.atendimento.id)
        registro.estado = "EM_EXECUCAO"
        registro.save(update_fields=["estado"])
        resposta = self.client.get(reverse("inicio"))
        self.assertContains(resposta, "Em execução")
        self.assertNotContains(resposta, "EM_EXECUCAO")
