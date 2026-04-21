from django.contrib import admin
from django.urls import path, include  # include: permite incluir rotas de outros arquivos urls.py

urlpatterns = [
    path('admin/', admin.site.urls),       # rota do painel de administração do Django (/admin/)
    path('', include('notes.urls')),       # todas as rotas do app notes são incluídas aqui (ex: /notes/, /notes/1/)
]
