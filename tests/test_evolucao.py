"""Verificações da evolução M01 (cliente) e M02 (catálogo da disciplina).

A escolha e a validação dos critérios precisam ser confirmadas pela responsável
pelo projeto. Estes testes complementam os testes já presentes no repositório.
"""
import unittest
from dataclasses import replace
from datetime import date
from django.test import TestCase
from django.urls import reverse
from apps.atendimentos.domain import Atendimento, DadosInvalidos
from apps.atendimentos.services import ServicoAtendimentos
from apps.priorizacao.policies import PrioridadePorCategoria, PrioridadeManual, ServicoDePriorizacao
from apps.persistencia.models import AtendimentoModel
from apps.persistencia.adapters import DjangoAtendimentoAdapter
from apps.interface_web.container import criar_servico_atendimentos


class RepositorioMemoria:
    def __init__(self):
        self.itens = []

    def salvar(self, atendimento):
        gravado = replace(atendimento, id=len(self.itens) + 1)
        self.itens.append(gravado)
        return gravado

    def listar(self):
        return list(self.itens)

    def obter_por_id(self, atendimento_id):
        return next((a for a in self.itens if a.id == atendimento_id), None)

    def atualizar_prioridade(self, atendimento_id, nova_prioridade):
        for indice, atendimento in enumerate(self.itens):
            if atendimento.id == atendimento_id:
                novo = replace(atendimento, prioridade=nova_prioridade)
                self.itens[indice] = novo
                return novo
        return None

    def atualizar_estado(self, atendimento_id, estado, concluido_em):
        for indice, atendimento in enumerate(self.itens):
            if atendimento.id == atendimento_id:
                novo = replace(atendimento, estado=estado, concluido_em=concluido_em)
                self.itens[indice] = novo
                return novo
        return None


class TestesDominioEvolucao(unittest.TestCase):
    def setUp(self):
        self.servico = ServicoAtendimentos(RepositorioMemoria(), PrioridadePorCategoria())

    def test_m02_categoria_precede_prioridade_manual(self):
        comum = self.servico.registrar("Cliente Comum", "Manutenção comum", "ALTA", categoria="GERAL")
        urgente = self.servico.registrar("Cliente Urgente", "Emergência", "BAIXA", categoria="EMERGENCIAL")
        self.assertEqual([x.id for x in self.servico.listar_por_prioridade()], [urgente.id, comum.id])

    def test_m02_mesma_categoria_usa_prioridade_manual_com_desempate_id(self):
        um = self.servico.registrar("Cliente 1", "Troca", "BAIXA", categoria="CORRETIVA")
        dois = self.servico.registrar("Cliente 2", "Troca", "ALTA", categoria="CORRETIVA")
        tres = self.servico.registrar("Cliente 3", "Troca", "ALTA", categoria="CORRETIVA")
        self.assertEqual([x.id for x in self.servico.listar_por_prioridade()], [dois.id, tres.id, um.id])

    def test_m02_rejeita_categoria_invalida(self):
        with self.assertRaises(DadosInvalidos):
            self.servico.registrar("Cliente", "Troca", "MEDIA", categoria="DESCONHECIDA")

    def test_m02_politica_original_pode_ser_injetada(self):
        servico_original = ServicoAtendimentos(RepositorioMemoria(), PrioridadeManual())
        comum = servico_original.registrar("Cliente 1", "Serviço", "ALTA", categoria="GERAL")
        urgente = servico_original.registrar("Cliente 2", "Serviço", "BAIXA", categoria="EMERGENCIAL")
        self.assertEqual([x.id for x in servico_original.listar_por_prioridade()], [comum.id, urgente.id])

    def test_m01_concluir_registra_data_informada(self):
        a = self.servico.registrar("Cliente", "Serviço")
        terminado = self.servico.concluir_atendimento(a.id, date(2026, 12, 1))
        self.assertEqual((terminado.estado, terminado.concluido_em), ("CONCLUIDO", date(2026, 12, 1)))

    def test_m01_reabrir_limpa_data_e_volta_em_execucao(self):
        a = self.servico.registrar("Cliente", "Serviço")
        self.servico.concluir_atendimento(a.id, date(2026, 12, 1))
        reaberto = self.servico.reabrir_atendimento(a.id)
        self.assertEqual(reaberto.estado, "EM_EXECUCAO")
        self.assertIsNone(reaberto.concluido_em)

    def test_m01_concluir_novamente_atualiza_data(self):
        a = self.servico.registrar("Cliente", "Serviço")
        self.servico.concluir_atendimento(a.id, date(2026, 12, 1))
        self.servico.reabrir_atendimento(a.id)
        atualizado = self.servico.concluir_atendimento(a.id, date(2026, 12, 10))
        self.assertEqual(atualizado.concluido_em, date(2026, 12, 10))

    def test_m01_bloqueia_concluir_duas_vezes(self):
        a = self.servico.registrar("Cliente", "Serviço")
        self.servico.concluir_atendimento(a.id, date(2026, 12, 1))
        with self.assertRaises(DadosInvalidos):
            self.servico.concluir_atendimento(a.id, date(2026, 12, 10))
        self.assertEqual(self.servico.obter_por_id(a.id).concluido_em, date(2026, 12, 1))

    def test_m01_bloqueia_reabertura_de_nao_concluido(self):
        a = self.servico.registrar("Cliente", "Serviço")
        with self.assertRaises(DadosInvalidos):
            self.servico.reabrir_atendimento(a.id)


class TestesIntegracaoEvolucao(TestCase):
    def test_m02_adapter_persiste_categoria_e_estado(self):
        a = DjangoAtendimentoAdapter().salvar(Atendimento("Cliente", "Serviço", "ALTA", categoria="EMERGENCIAL"))
        self.assertEqual(a.categoria, "EMERGENCIAL")
        self.assertEqual(DjangoAtendimentoAdapter().obter_por_id(a.id).categoria, "EMERGENCIAL")

    def test_m02_formulario_salva_categoria(self):
        resposta = self.client.post(reverse("novo_atendimento"), {
            "nome_cliente": "Cliente Fictício", "descricao": "Visita",
            "categoria": "PREVENTIVA", "prioridade": "MEDIA", "prazo_previsto": "",
        })
        self.assertEqual(resposta.status_code, 302)
        self.assertEqual(AtendimentoModel.objects.get().categoria, "PREVENTIVA")

    def test_m02_formulario_rejeita_categoria_invalida(self):
        resposta = self.client.post(reverse("novo_atendimento"), {
            "nome_cliente": "Cliente Fictício", "descricao": "Visita",
            "categoria": "DESCONHECIDA", "prioridade": "MEDIA", "prazo_previsto": "",
        })
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(AtendimentoModel.objects.count(), 0)

    def test_m02_listagem_do_sistema_usa_politica_por_categoria(self):
        repo = DjangoAtendimentoAdapter()
        comum = repo.salvar(Atendimento("Cliente", "Serviço geral", "ALTA", categoria="GERAL"))
        urgente = repo.salvar(Atendimento("Cliente", "Serviço emergencial", "BAIXA", categoria="EMERGENCIAL"))
        ids = [a.id for a in criar_servico_atendimentos().listar_por_prioridade()]
        self.assertEqual(ids, [urgente.id, comum.id])

    def test_m01_post_conclui_e_reabre_sem_perder_dados(self):
        repo = DjangoAtendimentoAdapter()
        a = repo.salvar(Atendimento("Cliente", "Serviço", "ALTA", categoria="CORRETIVA"))
        resp = self.client.post(reverse("concluir_atendimento", args=[a.id]))
        self.assertEqual(resp.status_code, 302)
        concluido = AtendimentoModel.objects.get(pk=a.id)
        self.assertEqual(concluido.estado, "CONCLUIDO")
        self.assertIsNotNone(concluido.concluido_em)
        resp = self.client.post(reverse("reabrir_atendimento", args=[a.id]))
        self.assertEqual(resp.status_code, 302)
        reaberto = AtendimentoModel.objects.get(pk=a.id)
        self.assertEqual(reaberto.estado, "EM_EXECUCAO")
        self.assertIsNone(reaberto.concluido_em)
        self.assertEqual(reaberto.categoria, "CORRETIVA")
        self.assertEqual(reaberto.prioridade, "ALTA")

    def test_m01_rotas_recusam_get(self):
        a = DjangoAtendimentoAdapter().salvar(Atendimento("Cliente", "Serviço"))
        self.assertEqual(self.client.get(reverse("concluir_atendimento", args=[a.id])).status_code, 405)
        self.assertEqual(self.client.get(reverse("reabrir_atendimento", args=[a.id])).status_code, 405)
