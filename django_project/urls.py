from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('sobre/', views.sobre, name='sobre nós'),
    path('politica/', views.politica, name='politica de privacidade'),
    path('trocas/', views.trocas, name='politica de trocas'),
    path('contato/', views.contato, name='contato'),
    path('produto/<str:id>', views.produto, name="produto"),
    path('teste', views.trigger_error),
    path('buscar/', views.buscar, name="buscar"),
    path('categoria/<int:id>', views.categoria, name="categoria"),
    path('login/', views.CustomLoginView.as_view(), name="login"),
    path('logout/', views.logout_view, name="logout"),
    path('cadastro/', views.cadastro, name="cadastro"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)