from django.db import models


class Curriculo(models.Model):
    ID_BASE = 1

    id = models.PositiveSmallIntegerField(primary_key=True)
    nome = models.CharField("Nome", max_length=150, blank=True)
    email = models.EmailField("E-mail", blank=True)
    formacao = models.TextField("Formação", blank=True)
    conhecimentos = models.TextField("Conhecimentos", blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(id=1), name="curriculo_apenas_base"),
        ]


class Projeto(models.Model):
    id = models.BigAutoField(primary_key=True)
    curriculo = models.ForeignKey(Curriculo, on_delete=models.CASCADE, related_name="projetos")
    nome = models.CharField("Nome do projeto", max_length=150)
    tecnologias = models.CharField("Tecnologias utilizadas", max_length=250)
    contribuicao = models.TextField("Contribuição concreta")

    class Meta:
        ordering = ["pk"]
