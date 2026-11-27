from django.contrib import admin
from .models import Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("nome", "preco", "validade")
    search_fields = ("nome", "descricao")
    list_filter = ("validade",)