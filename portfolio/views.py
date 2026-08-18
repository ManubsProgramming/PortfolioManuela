from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import SolicitacaoOrcamentoForm
from .models import Projeto


def home(request):
    projetos = Projeto.objects.filter(destaque=True)

    if request.method == "POST":
        form = SolicitacaoOrcamentoForm(request.POST)

        if form.is_valid():
            solicitacao = form.save()

            conteudo_email = f"""
Nova solicitação recebida pelo portfólio.

Nome: {solicitacao.nome}
E-mail: {solicitacao.email}
Telefone: {solicitacao.telefone or "Não informado"}
Empresa: {solicitacao.empresa or "Não informada"}
Serviço: {solicitacao.get_servico_display()}

Mensagem:

{solicitacao.mensagem}
"""

            try:
                send_mail(
                    subject=(
                        "Nova solicitação de orçamento — "
                        f"{solicitacao.nome}"
                    ),
                    message=conteudo_email,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[
                        settings.EMAIL_RECEIVER
                    ],
                    fail_silently=False,
                )
            except Exception:
                # A solicitação continua salva no banco
                # mesmo se o envio do e-mail falhar.
                pass

            messages.success(
                request,
                "Solicitação enviada com sucesso! "
                "Entrarei em contato em breve.",
            )

            return redirect(
                reverse("portfolio:home") + "#contato"
            )
    else:
        form = SolicitacaoOrcamentoForm()

    return render(
        request,
        "portfolio/home.html",
        {
            "projetos": projetos,
            "form": form,
        },
    )