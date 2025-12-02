from django.urls import path
from . import views

urlpatterns = [
    path('criar_usuarios/', views.criar_usuarios, name="criar_usuarios"),
    path('ler_usuarios/', views.ler_usuarios, name='ler_usuarios'),
    path('deletar_usuarios/<int:id>', views.deletar_usuarios, name='deletar_usuarios'),
    path('atualizar_usuarios/<int:id>', views.atualizar_usuarios, name='atualizar_usuarios')

]