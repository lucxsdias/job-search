from django.db import transaction
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from .dados import CANDIDATURAS, VAGAS
from .forms import CurriculoForm, ProjetosFormSet
from .models import Curriculo


def home(request):
    secoes = [
        {"id": "vagas", "titulo": "Vagas disponíveis", "cards": VAGAS},
        {"id": "candidaturas", "titulo": "Minhas candidaturas", "cards": CANDIDATURAS},
    ]
    return render(request, "oportunidades/home.html", {"secoes": secoes})


@require_http_methods(["GET", "HEAD", "POST"])
def curriculo(request):
    perfil = Curriculo.objects.filter(pk=Curriculo.ID_BASE).first()
    if perfil is None:
        perfil = Curriculo(pk=Curriculo.ID_BASE)

    dados = request.POST if request.method == "POST" else None
    formulario = CurriculoForm(dados, instance=perfil)
    projetos = ProjetosFormSet(dados, instance=perfil)
    if request.method == "POST":
        perfil_valido = formulario.is_valid()
        projetos_validos = projetos.is_valid()
        if perfil_valido and projetos_validos:
            with transaction.atomic():
                formulario.save()
                projetos.save()
            return redirect(reverse("curriculo", query={"salvo": 1}))

    return render(request, "oportunidades/curriculo.html", {
        "formulario": formulario,
        "projetos": projetos,
        "salvo": request.method == "GET" and request.GET.get("salvo") == "1",
    })
