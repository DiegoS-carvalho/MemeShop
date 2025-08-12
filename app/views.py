from django.shortcuts import render
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.contrib import messages
from app.models import Produto, Categoria

from app.forms import CustomUserCreationForm


def index(request):
  produtos = Produto.objects.all()
  return render(request, 'index.html', {'produtos': produtos})
  
def categoria(request, id):
  categoria = Categoria.objects.get(id=id)
  produtos = Produto.objects.filter(categoria=categoria)
  return render(request, 'categoria.html', {'produtos': produtos,
                                            'categoria': categoria,
                                            'categoria_selecionada': categoria})
def sobre(request):
  return render(request, 'sobre.html')
def politica(request):
  return render(request, 'politica.html')
def trocas(request):
  return render(request, 'trocas.html')
def contato(request):
  return render(request, 'contato.html')
def trigger_error():
  return 1 / 0

def produto (request, id):
    produto = Produto.objects.get(id=id)
    return render(request, 'produto.html', {'produto': produto})

def buscar(request):
  termo = request.GET.get('termo')
  produtos = Produto.objects.filter(nome__icontains=termo)
  if produtos:
    return render(request, 'buscar.html', {'produtos': produtos})
  return render(request, 'buscar.html', {'produtos': []})

def cadastro(request):
  if request.method == 'POST':
    form = CustomUserCreationForm(request.POST)
    if form.is_valid():
      user = form.save()
      login(request, user)
      messages.success(request, 'Cadastro realizado com sucesso!')
      return redirect('index')
    else:
      messages.error(request, 'Erro ao cadastrar usuário.')
  else:
    form = CustomUserCreationForm()
  return render(request, 'registration/cadastro.html', {'form': form})

class CustomLoginView(LoginView):
  template_name = 'registration/login.html'
  redirect_authenticated_user = True
  def get_success_url(self):
    return reverse_lazy('index')

def logout_view(request):
  logout(request)
  return redirect('index')
