from django.shortcuts import redirect, render
from .forms import ProdutoForm
from .models import Produto


def produto_list(request):
    produtos = Produto.objects.all()
    return render(request, "produtos/produto_list.html", {"produtos": produtos})


def produto_new(request):
    if request.method == "POST":
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("produto_list")
    else:
        form = ProdutoForm()

    return render(request, "produtos/produto_form.html", {"form": form})