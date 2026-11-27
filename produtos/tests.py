from datetime import date
from django.test import TestCase
from django.urls import reverse
from .models import Produto


class ProdutoViewTestCase(TestCase):
    def test_exibir_formulario_produto_new(self):
        response = self.client.get(reverse("produto_new"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cadastrar Novo Produto")

    def test_salvar_produto_via_formulario(self):
        dados = {
            "nome": "Kit Didático Programação Web",
            "descricao": "Material completo de apoio para desenvolvimento backend.",
            "preco": "149.90",
            "validade": date(2027, 12, 31),
        }
        response = self.client.post(reverse("produto_new"), data=dados)
        self.assertRedirects(response, reverse("produto_list"))
        self.assertEqual(Produto.objects.count(), 1)
        self.assertEqual(Produto.objects.first().nome, "Kit Didático Programação Web")