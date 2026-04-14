from django.urls import path

from . import views

urlpatterns = [
    path('notes/', views.api_notes),                   # GET: lista todas as notas | POST: cria nova nota
    path('notes/<int:note_id>/', views.api_note),      # GET: ler | PUT: editar | DELETE: apagar uma nota pelo id
]
