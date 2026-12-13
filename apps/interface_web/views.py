from django.urls import reverse
from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST, require_http_methods
from django.utils import timezone
from apps.atendimentos.domain import DadosInvalidos
from .container import criar_servico_atendimentos
from .forms import NovoAtendimentoForm, EditarPrioridadeForm, EditarPrazoForm


def inicio(request):
    """Abas filtradas após ordenação pela política de prioridade configurada."""
    todos = criar_servico_atendimentos().listar_por_prioridade()
    pendentes = [a for a in todos if a.estado not in ("CONCLUIDO", "CANCELADO")]
    concluidos = [a for a in todos if a.estado == "CONCLUIDO"]
    cancelados = [a for a in todos if a.estado == "CANCELADO"]
    aba_ativa = request.GET.get("aba", "pendentes")
    if aba_ativa not in ("pendentes", "concluidos", "cancelados"):
        aba_ativa = "pendentes"
    por_aba = {"pendentes": pendentes, "concluidos": concluidos, "cancelados": cancelados}
    return render(request, "interface_web/inicio.html", {
        "atendimentos": por_aba[aba_ativa],
        "aba_ativa": aba_ativa,
        "total_pendentes": len(pendentes),
        "total_concluidos": len(concluidos),
        "total_cancelados": len(cancelados),
    })


def novo_atendimento(request):
    if request.method == "POST":
        form = NovoAtendimentoForm(request.POST)
        if form.is_valid():
            criar_servico_atendimentos().registrar(**form.cleaned_data)
            messages.success(request, "Atendimento registrado com sucesso.")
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


def editar_prazo(request, atendimento_id: int):
    servico = criar_servico_atendimentos()
    atendimento = servico.obter_por_id(atendimento_id)
    if atendimento is None:
        raise Http404("Atendimento não encontrado")

    if request.method == "POST":
        form = EditarPrazoForm(request.POST)
        if form.is_valid():
            try:
                servico.alterar_prazo(atendimento_id, form.cleaned_data["prazo_previsto"])
            except LookupError as erro:
                raise Http404("Atendimento não encontrado") from erro
            messages.success(request, "Prazo previsto atualizado com sucesso.")
            return redirect("inicio")
    else:
        form = EditarPrazoForm(initial={"prazo_previsto": atendimento.prazo_previsto})

    return render(request, "interface_web/editar_prazo.html", {
        "form": form,
        "atendimento": atendimento,
    })


@require_http_methods(["GET", "POST"])
def cancelar_atendimento(request, atendimento_id: int):
    """Confirma a desistência e preserva o registro com estado CANCELADO."""
    servico = criar_servico_atendimentos()
    atendimento = servico.obter_por_id(atendimento_id)
    if atendimento is None:
        raise Http404("Atendimento não encontrado")
    if request.method == "POST":
        try:
            servico.cancelar_atendimento(atendimento_id)
        except LookupError as erro:
            raise Http404("Atendimento não encontrado") from erro
        except DadosInvalidos as erro:
            messages.error(request, str(erro))
            return redirect("inicio")
        messages.success(request, "Atendimento cancelado. O histórico foi preservado.")
        return redirect(f"{reverse('inicio')}?aba=cancelados")
    return render(request, "interface_web/cancelar_atendimento.html", {
        "atendimento": atendimento,
    })


@require_POST
def reativar_atendimento(request, atendimento_id: int):
    try:
        criar_servico_atendimentos().reativar_atendimento(atendimento_id)
    except LookupError as erro:
        raise Http404("Atendimento não encontrado") from erro
    except DadosInvalidos as erro:
        messages.error(request, str(erro))
        return redirect(f"{reverse('inicio')}?aba=cancelados")
    messages.success(request, "Atendimento reativado e movido para Pendentes.")
    return redirect(f"{reverse('inicio')}?aba=pendentes")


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
