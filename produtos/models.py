from django.db import models


class Produto(models.Model):
    nome = models.CharField("Nome", max_length=150)
    descricao = models.TextField("Descrição")
    preco = models.DecimalField("Preço", max_digits=10, decimal_places=2)
    validade = models.DateField("Validade")

    class Meta:
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["nome"]

    def __str__(self) -> str:
        return f"{self.nome} - R$ {self.preco}"