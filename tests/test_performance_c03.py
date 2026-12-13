r"""Ensaio C03: 100 atendimentos, cinco carregamentos da listagem.

Execute isoladamente:
    .\.venv\Scripts\python.exe manage.py test tests.performance_c03 -v 2

O Django cria e descarta um banco de testes separado do db.sqlite3.
"""

from statistics import mean
from time import perf_counter

from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from django.urls import reverse

from apps.persistencia.models import AtendimentoModel


class TesteDesempenhoC03(TestCase):
    def test_listagem_de_100_atendimentos_em_ate_2_segundos(self):
        categorias = ("EMERGENCIAL", "CORRETIVA", "PREVENTIVA", "GERAL")
        prioridades = ("ALTA", "MEDIA", "BAIXA")

        AtendimentoModel.objects.bulk_create(
            [
                AtendimentoModel(
                    nome_cliente=f"Cliente fictício {i:03d}",
                    descricao=f"Serviço de manutenção {i:03d}",
                    categoria=categorias[i % len(categorias)],
                    prioridade=prioridades[i % len(prioridades)],
                    estado="SOLICITADO",
                )
                for i in range(1, 101)
            ]
        )
        self.assertEqual(AtendimentoModel.objects.count(), 100)

        tempos = []
        consultas_por_execucao = []
        endereco = reverse("inicio") + "?aba=pendentes"

        for tentativa in range(1, 6):
            inicio = perf_counter()
            with CaptureQueriesContext(connection) as consultas:
                resposta = self.client.get(endereco)
            duracao = perf_counter() - inicio

            self.assertEqual(resposta.status_code, 200)
            self.assertEqual(len(resposta.context["atendimentos"]), 100)
            tempos.append(duracao)
            consultas_por_execucao.append(len(consultas))
            print(
                f"C03 | Execução {tentativa}: {duracao:.4f} s "
                f"| consultas SQL: {len(consultas)}",
                flush=True,
            )

        aprovadas = sum(tempo <= 2.0 for tempo in tempos)
        print(f"C03 | Média: {mean(tempos):.4f} s", flush=True)
        print(f"C03 | Maior tempo: {max(tempos):.4f} s", flush=True)
        print(f"C03 | Dentro de 2 s: {aprovadas}/5 ({aprovadas * 20}%)", flush=True)
        print(
            "C03 | Observação: medição local via cliente de testes Django; "
            "não inclui navegador, rede ou múltiplos usuários.",
            flush=True,
        )

        # Em cinco execuções, atingir >=95% exige cinco sucessos.
        self.assertEqual(
            aprovadas,
            5,
            "O cenário C03 exige que todas as cinco medições fiquem em até 2 segundos.",
        )
