from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse

from .dados import CANDIDATURAS, VAGAS
from .models import Curriculo, Projeto


class HomeTests(SimpleTestCase):
    def test_renderiza_as_duas_listas(self):
        resposta = self.client.get(reverse("home"))
        self.assertTemplateUsed(resposta, "oportunidades/home.html")
        self.assertTemplateUsed(resposta, "oportunidades/card.html")
        self.assertContains(resposta, "Ver todas", count=2)
        self.assertContains(resposta, "<article>", count=len(VAGAS) + len(CANDIDATURAS))
        for lista in (VAGAS, CANDIDATURAS):
            self.assertGreaterEqual(len(lista), 4)
            for vaga in lista:
                self.assertContains(resposta, vaga["cargo"])

    def test_detalhes_da_demonstracao(self):
        resposta = self.client.get("/")
        self.assertContains(resposta, "Não informado")
        self.assertNotContains(resposta, "Candidatar-se no site da empresa")
        self.assertContains(resposta, "Gerar currículo para esta vaga", count=len(VAGAS))
        for candidatura in CANDIDATURAS:
            for _, evento in candidatura["historico"]:
                self.assertContains(resposta, evento)


class CurriculoTests(TestCase):
    def setUp(self):
        self.url = reverse("curriculo")
        self.dados = {
            "nome": "Ana",
            "projetos-TOTAL_FORMS": "1",
            "projetos-INITIAL_FORMS": "0",
        }

    def test_navega_da_home_ao_curriculo_e_de_volta(self):
        home = self.client.get(reverse("home"))
        self.assertContains(home, f'href="{self.url}"')
        self.assertContains(home, 'href="/" aria-current="page"')

        curriculo = self.client.get(self.url)
        self.assertContains(curriculo, f'href="{self.url}" aria-current="page"')
        self.assertContains(curriculo, '<a class="voltar" href="/">← Voltar à Home</a>', html=True)
        self.assertEqual(curriculo.context["formulario"]["nome"].value(), "")
        self.assertFalse(Curriculo.objects.exists())
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)

    def test_salva_curriculo_parcial_e_reabre_em_outra_requisicao(self):
        resposta = self.client.post(self.url, self.dados, follow=True)
        self.assertRedirects(resposta, f"{self.url}?salvo=1")
        self.assertContains(resposta, "Currículo salvo com sucesso.")

        reaberto = Client().get(self.url)
        self.assertEqual(reaberto.context["formulario"]["nome"].value(), "Ana")
        self.assertEqual(Curriculo.objects.get().email, "")
        self.assertFalse(Projeto.objects.exists())

    def test_adiciona_e_edita_projetos_sem_duplicar(self):
        dados = {
            **self.dados,
            "email": "ana@example.com",
            "formacao": "Engenharia de Software",
            "conhecimentos": "Python e SQL",
            "projetos-TOTAL_FORMS": "2",
            "projetos-0-nome": "Agenda",
            "projetos-0-tecnologias": "Python",
            "projetos-0-contribuicao": "Implementei o cadastro de eventos.",
            "projetos-1-nome": "Painel",
            "projetos-1-tecnologias": "SQL",
            "projetos-1-contribuicao": "Escrevi as consultas de relatórios.",
        }
        self.assertRedirects(self.client.post(self.url, dados), f"{self.url}?salvo=1")
        perfil = Curriculo.objects.get()
        self.assertEqual(perfil.email, dados["email"])
        self.assertEqual(perfil.formacao, dados["formacao"])
        self.assertEqual(perfil.conhecimentos, dados["conhecimentos"])
        agenda, painel = perfil.projetos.all()

        reaberto = self.client.get(self.url)
        self.assertEqual(reaberto.context["projetos"].initial_form_count(), 2)
        self.assertContains(reaberto, 'id="modelo-projeto"')
        self.assertContains(reaberto, 'name="projetos-__prefix__-nome"')
        self.assertEqual(reaberto.context["projetos"][0]["nome"].value(), "Agenda")

        dados.update({
            "nome": "Ana Silva",
            "projetos-TOTAL_FORMS": "3",
            "projetos-INITIAL_FORMS": "2",
            "projetos-0-id": str(agenda.pk),
            "projetos-0-nome": "Agenda web",
            "projetos-0-tecnologias": "Python e Django",
            "projetos-0-contribuicao": "Implementei alertas de eventos.",
            "projetos-1-id": str(painel.pk),
        })
        for _ in range(2):
            self.assertRedirects(self.client.post(self.url, dados), f"{self.url}?salvo=1")

        self.assertEqual(Curriculo.objects.get().pk, perfil.pk)
        self.assertEqual(Curriculo.objects.get().nome, "Ana Silva")
        self.assertEqual(Projeto.objects.count(), 2)
        agenda.refresh_from_db()
        self.assertEqual(agenda.nome, dados["projetos-0-nome"])
        self.assertEqual(agenda.tecnologias, dados["projetos-0-tecnologias"])
        self.assertEqual(agenda.contribuicao, dados["projetos-0-contribuicao"])
        self.assertEqual(Client().get(self.url).context["projetos"][1]["nome"].value(), "Painel")

    def test_exibe_erros_nos_campos_e_mantem_dados_digitados(self):
        resposta = self.client.post(self.url, {
            **self.dados,
            "email": "invalido",
            "projetos-0-nome": "Agenda",
            "projetos-0-tecnologias": "Django",
        })
        self.assertFormError(resposta.context["formulario"], "email", "Informe um endereço de email válido.")
        self.assertFormError(resposta.context["projetos"][0], "contribuicao", "Este campo é obrigatório.")
        self.assertContains(resposta, 'id="id_email_error"')
        self.assertContains(resposta, 'id="id_projetos-0-contribuicao_error"')
        self.assertContains(resposta, 'value="invalido"')
        self.assertContains(resposta, 'value="Ana"')
        self.assertContains(resposta, 'value="Agenda"')
        self.assertContains(resposta, 'value="Django"')
        self.assertFalse(Curriculo.objects.exists())
        self.assertFalse(Projeto.objects.exists())
