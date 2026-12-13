from django import forms


class NovoAtendimentoForm(forms.Form):
    nome_cliente = forms.CharField(max_length=120, label="Nome fictício do cliente")
    descricao = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), label="Serviço solicitado")
    categoria = forms.ChoiceField(
        choices=[
            ("GERAL", "Geral"),
            ("EMERGENCIAL", "Emergencial"),
            ("CORRETIVA", "Corretiva"),
            ("PREVENTIVA", "Preventiva"),
        ],
        label="Categoria do serviço (regra provisória)",
        initial="GERAL",
        required=False,  # Aceita formulários antigos de cadastro, que não enviam este campo.
    )
    prioridade = forms.ChoiceField(
        choices=[("ALTA", "Alta"), ("MEDIA", "Média"), ("BAIXA", "Baixa")],
        label="Prioridade manual (desempate dentro da categoria)",
        initial="MEDIA",
    )
    prazo_previsto = forms.DateField(
        required=False,
        label="Prazo previsto (opcional)",
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        input_formats=["%Y-%m-%d"],
    )


class EditarPrioridadeForm(forms.Form):
    prioridade = forms.ChoiceField(
        choices=[("ALTA", "Alta"), ("MEDIA", "Média"), ("BAIXA", "Baixa")],
        label="Prioridade manual",
    )

class EditarPrazoForm(forms.Form):
    prazo_previsto = forms.DateField(
        label="Novo prazo previsto (opcional)",
        required=False,
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        input_formats=["%Y-%m-%d"],
        help_text="Deixe vazio para remover o prazo previsto.",
    )

