from django.test import TestCase
from django.urls import reverse
from apps.persistencia.adapters import DjangoAtendimentoAdapter
from apps.atendimentos.domain import Atendimento
from apps.persistencia.models import AtendimentoModel


class TestesDeIntegracao(TestCase):
    def test_salva_e_recupera_atendimento_via_adapter(self):
        repo = DjangoAtendimentoAdapter()
        salvo = repo.salvar(Atendimento("Cliente Teste", "Troca de tomada", "ALTA"))
        self.assertIsNotNone(salvo.id)
        self.assertEqual(repo.listar()[0].descricao, "Troca de tomada")

    def test_pagina_inicial_carrega(self):
        resposta = self.client.get(reverse("inicio"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Atendimentos")

    def test_cadastro_por_formulario(self):
        resposta = self.client.post(reverse("novo_atendimento"), {
            "nome_cliente": "Cliente Fictício",
            "descricao": "Revisão de aparelho",
            "prioridade": "ALTA",
            "prazo_previsto": "",
        })
        self.assertEqual(resposta.status_code, 302)
        self.assertEqual(AtendimentoModel.objects.count(), 1)
        self.assertEqual(AtendimentoModel.objects.first().estado, "SOLICITADO")

    def test_formulario_invalido_nao_salva(self):
        resposta = self.client.post(reverse("novo_atendimento"), {
            "nome_cliente": "", "descricao": "Revisão", "prioridade": "MEDIA"
        })
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(AtendimentoModel.objects.count(), 0)

    def test_alteracao_de_prioridade_atualiza_a_ordem(self):
        primeiro = DjangoAtendimentoAdapter().salvar(
            Atendimento("Cliente Fictício A", "Serviço A", "BAIXA")
        )
        segundo = DjangoAtendimentoAdapter().salvar(
            Atendimento("Cliente Fictício B", "Serviço B", "ALTA")
        )
        from apps.interface_web.container import criar_servico_atendimentos
        antes = criar_servico_atendimentos().listar_por_prioridade()
        self.assertEqual([item.id for item in antes], [segundo.id, primeiro.id])

        resposta = self.client.post(
            reverse("editar_prioridade", args=[primeiro.id]),
            {"prioridade": "ALTA"},
        )
        self.assertEqual(resposta.status_code, 302)
        self.assertEqual(AtendimentoModel.objects.get(pk=primeiro.id).prioridade, "ALTA")
        depois = criar_servico_atendimentos().listar_por_prioridade()
        self.assertEqual([item.id for item in depois], [primeiro.id, segundo.id])

    def test_formulario_de_edicao_mostra_prioridade_existente(self):
        atendimento = DjangoAtendimentoAdapter().salvar(
            Atendimento("Cliente Fictício", "Revisão", "BAIXA")
        )
        resposta = self.client.get(reverse("editar_prioridade", args=[atendimento.id]))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Editar prioridade")
        self.assertEqual(resposta.context["form"]["prioridade"].value(), "BAIXA")

    def test_prioridade_invalida_nao_modifica_cadastro(self):
        atendimento = DjangoAtendimentoAdapter().salvar(
            Atendimento("Cliente Fictício", "Revisão", "BAIXA")
        )
        resposta = self.client.post(
            reverse("editar_prioridade", args=[atendimento.id]),
            {"prioridade": "URGENTISSIMA"},
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(AtendimentoModel.objects.get(pk=atendimento.id).prioridade, "BAIXA")
