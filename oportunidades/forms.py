from django import forms

from .models import Curriculo, Projeto


class CurriculoForm(forms.ModelForm):
    class Meta:
        model = Curriculo
        fields = ["nome", "email", "formacao", "conhecimentos"]
        widgets = {
            "nome": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "formacao": forms.Textarea(attrs={"rows": 3}),
            "conhecimentos": forms.Textarea(attrs={"rows": 3}),
        }


class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ["nome", "tecnologias", "contribuicao"]
        widgets = {"contribuicao": forms.Textarea(attrs={"rows": 3})}


ProjetosFormSet = forms.inlineformset_factory(
    Curriculo, Projeto, form=ProjetoForm, extra=1, can_delete=False,
)
