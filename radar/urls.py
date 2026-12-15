from django.urls import path

from oportunidades.views import curriculo, home

urlpatterns = [
    path("", home, name="home"),
    path("curriculo/", curriculo, name="curriculo"),
]
