"""Modelo de armazenamento do protótipo, usando dados fictícios."""
from django.db import models


class AtendimentoModel(models.Model):
    class Prioridade(models.TextChoices):
        ALTA = "ALTA", "Alta (provisória)"
        MEDIA = "MEDIA", "Média (provisória)"
        BAIXA = "BAIXA", "Baixa (provisória)"

    class Categoria(models.TextChoices):
        EMERGENCIAL = "EMERGENCIAL", "Emergencial"
        CORRETIVA = "CORRETIVA", "Corretiva"
        PREVENTIVA = "PREVENTIVA", "Preventiva"
        GERAL = "GERAL", "Geral"

    nome_cliente = models.CharField(max_length=120)
    descricao = models.TextField()
    prioridade = models.CharField(max_length=5, choices=Prioridade.choices, default=Prioridade.MEDIA)
    categoria = models.CharField(max_length=12, choices=Categoria.choices, default=Categoria.GERAL)
    prazo_previsto = models.DateField(blank=True, null=True)
    estado = models.CharField(max_length=24, default="SOLICITADO")
    concluido_em = models.DateField(blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]
        verbose_name = "atendimento"
        verbose_name_plural = "atendimentos"

    def __str__(self):
        return f"{self.nome_cliente} — {self.categoria} — {self.prioridade}"
