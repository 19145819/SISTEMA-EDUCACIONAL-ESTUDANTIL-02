from django import forms
from .models import Produto


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ["nome", "descricao", "preco", "validade"]
        widgets = {
            "nome": forms.TextInput(
                attrs={"placeholder": "Ex.: Apostila de Python e Django"}
            ),
            "descricao": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Descreva os detalhes e especificações do produto...",
                }
            ),
            "preco": forms.NumberInput(
                attrs={"step": "0.01", "min": "0", "placeholder": "0.00"}
            ),
            "validade": forms.DateInput(attrs={"type": "date"}),
        }