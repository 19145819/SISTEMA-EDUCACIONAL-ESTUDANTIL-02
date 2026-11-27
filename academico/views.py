from django.shortcuts import render
from .models import Aluno, Curso


def home(request):
    contexto = {
        "total_alunos": Aluno.objects.count(),
        "total_cursos": Curso.objects.count(),
    }
    return render(request, "academico/home.html", contexto)


def lista_alunos(request):
    alunos = Aluno.objects.prefetch_related("cursos").all()
    return render(request, "academico/lista_alunos.html", {"alunos": alunos})


def lista_cursos(request):
    cursos = Curso.objects.prefetch_related("alunos").all()
    return render(request, "academico/lista_cursos.html", {"cursos": cursos})