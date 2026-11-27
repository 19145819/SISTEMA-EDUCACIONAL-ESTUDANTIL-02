from django.contrib import admin
from .models import Aluno, Curso


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "descricao_resumida", "total_alunos")
    search_fields = ("titulo", "descricao")

    @admin.display(description="Descrição")
    def descricao_resumida(self, obj: Curso) -> str:
        return f"{obj.descricao[:75]}..." if len(obj.descricao) > 75 else obj.descricao

    @admin.display(description="Alunos Matriculados")
    def total_alunos(self, obj: Curso) -> int:
        return obj.alunos.count()


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("nome", "sobrenome", "email", "cursos_matriculados")
    search_fields = ("nome", "sobrenome", "email")
    list_filter = ("cursos",)
    filter_horizontal = ("cursos",)

    @admin.display(description="Cursos")
    def cursos_matriculados(self, obj: Aluno) -> str:
        cursos = obj.cursos.all()
        return ", ".join(curso.titulo for curso in cursos) if cursos else "Nenhum curso"