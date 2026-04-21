from django.shortcuts import render, redirect, get_object_or_404
from .models import Livre
from .forms import LivreForm, RegisterForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('liste')
    return render(request, 'register.html', {'form': form})

def login_view(request):
    error = ""
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('liste')
        else:
            error = "Login incorrect"
    return render(request, 'login.html', {'error': error})

def logout_view(request):
    logout(request)
    return redirect('login')

def liste(request):
    livres = Livre.objects.all()
    return render(request, 'liste.html', {'livres': livres})

@login_required
def create_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            livre = form.save(commit=False)
            livre.proprietaire = request.user
            livre.save()
            return redirect('liste')
    else:
        form = LivreForm()

    return render(request, 'form.html', {'form': form, 'titre': 'Ajouter Livre'})

@login_required
def update_livre(request, id):
    livre = get_object_or_404(Livre, id=id)

    if livre.proprietaire != request.user:
        return redirect('liste')

    if request.method == 'POST':
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            return redirect('liste')
    else:
        form = LivreForm(instance=livre)

    return render(request, 'form.html', {'form': form, 'titre': 'Modifier Livre'})

@login_required
def delete_livre(request, id):
    livre = get_object_or_404(Livre, id=id)

    if livre.proprietaire != request.user:
        return redirect('liste')

    livre.delete()
    return redirect('liste')