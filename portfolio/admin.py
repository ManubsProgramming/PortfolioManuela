from django.contrib import admin

from .models import Projeto, SolicitacaoOrcamento


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = (
        "titulo",
        "tecnologias",
        "destaque",
        "criado_em",
    )
    list_filter = ("destaque", "criado_em")
    search_fields = ("titulo", "descricao", "tecnologias")
    list_editable = ("destaque",)


@admin.register(SolicitacaoOrcamento)
class SolicitacaoOrcamentoAdmin(admin.ModelAdmin):
    list_display = (
        "nome",
        "email",
        "servico",
        "status",
        "criada_em",
    )
    list_filter = ("servico", "status", "criada_em")
    search_fields = (
        "nome",
        "email",
        "telefone",
        "empresa",
    )
    list_editable = ("status",)
    readonly_fields = ("criada_em",)