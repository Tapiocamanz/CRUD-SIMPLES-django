from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario
from django.http import HttpResponse

def criar_usuarios(request):
    if request.method == 'GET':
        return render(request, 'criar_usuarios.html')
    elif request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        senha_confirmar = request.POST.get('senha_confirmar')

        if senha == senha_confirmar:
            usuario = Usuario(
                nome = nome,
                email = email,
                senha = senha
            )
            usuario.save()

            return redirect(ler_usuarios)
        
        else:
            return render(request, 'criar_usuarios.html', {
                'erro':'As senhas não coincidem'
            })  

def ler_usuarios(request):
    if request.method == 'GET':
        usuarios = Usuario.objects.all()
        print(usuarios)
        return render(request, 'ler_usuarios.html',{'usuarios':usuarios})
    
def deletar_usuarios(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    usuario.delete()
    return redirect(ler_usuarios)


def atualizar_usuarios(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    nome = request.POST.get('nome')
    email = request.POST.get('email')
    usuario.nome=nome
    usuario.email=email
    usuario.save()
    return redirect(ler_usuarios)