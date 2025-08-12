from django.contrib import admin
from django.contrib.auth.admin import UserAdmin # Resgistra o modelo de usuário personalizado
from django.contrib.auth import get_user_model # Importa o modelo de usuário personalizado
from .models import Produto, Categoria

User = get_user_model()
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('id', 'username', 'email', 'cpf', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'cpf')
    list_filter = ('username', 'email', 'cpf')
    fieldsets = UserAdmin.fieldsets + (("Informações do cliente", {'fields': ('cpf',)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Informações do cliente", {'fields': ('cpf')}),)

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'descricao', 'preco', 'autor', 'imagem')
    search_fields = ('nome', 'descricao', 'autor')
    list_filter = ('nome', 'autor')
    ordering = ('nome',)

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')
    search_fields = ('nome',)
    list_filter = ('nome',)
