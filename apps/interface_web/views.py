from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from django.utils import timezone
from apps.atendimentos.domain import DadosInvalidos
from .container import criar_servico_atendimentos
from .forms import NovoAtendimentoForm, EditarPrioridadeForm


def inicio(request):
    atendimentos = criar_servico_atendimentos().listar_por_prioridade()
    return render(request, "interface_web/inicio.html", {"atendimentos": atendimentos})


def novo_atendimento(request):
    if request.method == "POST":
        form = NovoAtendimentoForm(request.POST)
        if form.is_valid():
            criar_servico_atendimentos().registrar(**form.cleaned_data)
            messages.success(request, "Atendimento fictício registrado com sucesso.")
            return redirect("inicio")
    else:
        form = NovoAtendimentoForm()
    return render(request, "interface_web/novo_atendimento.html", {"form": form})


def editar_prioridade(request, atendimento_id: int):
    servico = criar_servico_atendimentos()
    atendimento = servico.obter_por_id(atendimento_id)
    if atendimento is None:
        raise Http404("Atendimento não encontrado")

    if request.method == "POST":
        form = EditarPrioridadeForm(request.POST)
        if form.is_valid():
            try:
                servico.alterar_prioridade(atendimento_id, form.cleaned_data["prioridade"])
            except LookupError as erro:
                raise Http404("Atendimento não encontrado") from erro
            messages.success(request, "Prioridade atualizada com sucesso.")
            return redirect("inicio")
    else:
        form = EditarPrioridadeForm(initial={"prioridade": atendimento.prioridade})

    return render(request, "interface_web/editar_prioridade.html", {
        "form": form,
        "atendimento": atendimento,
    })


@require_POST
def concluir_atendimento(request, atendimento_id: int):
    try:
        criar_servico_atendimentos().concluir_atendimento(atendimento_id, hoje=timezone.localdate())
    except LookupError as erro:
        raise Http404("Atendimento não encontrado") from erro
    except DadosInvalidos as erro:
        messages.error(request, str(erro))
    else:
        messages.success(request, "Atendimento concluído. Data registrada automaticamente.")
    return redirect("inicio")


@require_POST
def reabrir_atendimento(request, atendimento_id: int):
    try:
        criar_servico_atendimentos().reabrir_atendimento(atendimento_id)
    except LookupError as erro:
        raise Http404("Atendimento não encontrado") from erro
    except DadosInvalidos as erro:
        messages.error(request, str(erro))
    else:
        messages.success(request, "Atendimento reaberto. Data anterior de conclusão removida.")
    return redirect("inicio")
