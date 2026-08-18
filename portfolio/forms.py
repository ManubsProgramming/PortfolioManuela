from django import forms

from .models import SolicitacaoOrcamento


class SolicitacaoOrcamentoForm(forms.ModelForm):
    class Meta:
        model = SolicitacaoOrcamento

        fields = [
            "nome",
            "email",
            "telefone",
            "empresa",
            "servico",
            "mensagem",
        ]

        widgets = {
            "nome": forms.TextInput(
                attrs={"placeholder": "Seu nome"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "voce@email.com"}
            ),
            "telefone": forms.TextInput(
                attrs={"placeholder": "(00) 00000-0000"}
            ),
            "empresa": forms.TextInput(
                attrs={"placeholder": "Empresa (opcional)"}
            ),
            "servico": forms.Select(),
            "mensagem": forms.Textarea(
                attrs={
                    "placeholder": (
                        "Conte um pouco sobre seu projeto..."
                    ),
                    "rows": 5,
                }
            ),
        }

    def clean_mensagem(self):
        mensagem = self.cleaned_data["mensagem"].strip()

        if len(mensagem) < 20:
            raise forms.ValidationError(
                "Conte um pouco mais sobre o projeto."
            )

        return mensagem