"""Adiciona campos para classificação e conclusão, preservando dados existentes."""
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("persistencia", "0001_initial")]

    operations = [
        migrations.AddField(
            model_name="atendimentomodel",
            name="categoria",
            field=models.CharField(
                choices=[
                    ("EMERGENCIAL", "Emergencial"),
                    ("CORRETIVA", "Corretiva"),
                    ("PREVENTIVA", "Preventiva"),
                    ("GERAL", "Geral"),
                ],
                default="GERAL",
                max_length=12,
            ),
        ),
        migrations.AddField(
            model_name="atendimentomodel",
            name="concluido_em",
            field=models.DateField(blank=True, null=True),
        ),
    ]
