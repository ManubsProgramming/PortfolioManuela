from django.db import models


class Projeto(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    tecnologias = models.CharField(max_length=255)
    imagem = models.ImageField(
        upload_to="projetos/",
        blank=True,
        null=True,
    )
    link_projeto = models.URLField(blank=True)
    link_github = models.URLField(blank=True)
    destaque = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.titulo


class SolicitacaoOrcamento(models.Model):
    SERVICOS = [
        ("site", "Desenvolvimento Web"),
        ("sistema", "Sistema sob medida"),
        ("api", "API e integração"),
        ("outro", "Outro"),
    ]

    STATUS = [
        ("nova", "Nova"),
        ("contato", "Em contato"),
        ("finalizada", "Finalizada"),
    ]

    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=30, blank=True)
    empresa = models.CharField(max_length=120, blank=True)
    servico = models.CharField(
        max_length=20,
        choices=SERVICOS,
    )
    mensagem = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="nova",
    )
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criada_em"]
        verbose_name = "Solicitação de orçamento"
        verbose_name_plural = "Solicitações de orçamento"

    def __str__(self):
        return f"{self.nome} — {self.get_servico_display()}"