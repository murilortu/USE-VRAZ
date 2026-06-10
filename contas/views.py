from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Usuario


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        
        if not email or not password:
            messages.error(request, 'Email e senha são obrigatórios.')
            return render(request, 'contas/login.html')
        
        # Autenticar usando email (que é o USERNAME_FIELD)
        usuario = authenticate(request, username=email, password=password)
        if usuario is not None:
            login(request, usuario)
            messages.success(request, f'Bem-vindo, {usuario.username}!')
            return redirect(request.GET.get('next', 'catalogo:home'))
        else:
            messages.error(request, 'Email ou senha incorretos.')
        
        return render(request, 'contas/login.html', {'email': email})
    
    return render(request, 'contas/login.html')


def cadastro(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')

        # Validações
        erros = []
        
        if not email:
            erros.append('Email é obrigatório.')
        elif Usuario.objects.filter(email=email).exists():
            erros.append('Este email já está cadastrado.')
        
        if not username:
            erros.append('Nome de usuário é obrigatório.')
        elif Usuario.objects.filter(username=username).exists():
            erros.append('Este nome de usuário já está em uso.')
        
        if not password:
            erros.append('Senha é obrigatória.')
        elif len(password) < 6:
            erros.append('Senha deve ter pelo menos 6 caracteres.')
        
        if password != password_confirm:
            erros.append('As senhas não conferem.')
        
        if erros:
            for erro in erros:
                messages.error(request, erro)
            context = {
                'email': email,
                'username': username,
            }
            return render(request, 'contas/cadastro.html', context)
        
        # Criar usuário
        usuario = Usuario.objects.create_user(
            username=username,
            email=email,
            password=password,
        )
        messages.success(request, 'Conta criada com sucesso! Você foi autenticado.')
        login(request, usuario)
        return redirect('catalogo:home')
    
    return render(request, 'contas/cadastro.html')


@login_required(login_url='contas:login')
def perfil(request):
    return render(request, 'contas/perfil.html')