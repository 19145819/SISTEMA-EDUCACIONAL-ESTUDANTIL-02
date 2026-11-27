from django.db import models


class Curso(models.Model):
    titulo = models.CharField("Título", max_length=150)
    descricao = models.TextField("Descrição")

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ["titulo"]

    def __str__(self) -> str:
        return self.titulo


class Aluno(models.Model):
    nome = models.CharField("Nome", max_length=100)
    sobrenome = models.CharField("Sobrenome", max_length=120)
    email = models.EmailField("E-mail", unique=True)
    cursos = models.ManyToManyField(
        Curso,
        related_name="alunos",
        blank=True,
        verbose_name="Cursos Matriculados",
    )

    class Meta:
        verbose_name = "Aluno"
        verbose_name_plural = "Alunos"
        ordering = ["nome", "sobrenome"]

    def __str__(self) -> str:
        return f"{self.nome} {self.sobrenome}"