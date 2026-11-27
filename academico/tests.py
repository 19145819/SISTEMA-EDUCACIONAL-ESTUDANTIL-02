from django.test import TestCase
from django.urls import reverse
from .models import Aluno, Curso


class AcademicoTestCase(TestCase):
    def setUp(self):
        self.curso_python = Curso.objects.create(
            titulo="Python Web com Django",
            descricao="Desenvolvimento de aplicações web completas com Django e Django Admin.",
        )
        self.curso_banco = Curso.objects.create(
            titulo="Banco de Dados Relacional",
            descricao="Modelagem, consultas SQL e integridade referencial.",
        )
        self.aluno = Aluno.objects.create(
            nome="Lucas",
            sobrenome="Melo",
            email="lucas.melo@exemplo.com",
        )
        self.aluno.cursos.add(self.curso_python, self.curso_banco)

    def test_relacionamento_muitos_para_muitos(self):
        self.assertEqual(self.aluno.cursos.count(), 2)
        self.assertIn(self.aluno, self.curso_python.alunos.all())

    def test_pagina_lista_alunos(self):
        response = self.client.get(reverse("lista_alunos"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lucas")
        self.assertContains(response, "Python Web com Django")

    def test_pagina_lista_cursos(self):
        response = self.client.get(reverse("lista_cursos"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Banco de Dados Relacional")