#é o responsável por associar uma rota a uma view

from django.urls import path

from . import views
#path é uma funcao do django que associa uma url a uma view

urlpatterns = [
    path('', views.index, name='index'),#pagina principal
    path('delete/<int:id>', views.delete, name='delete'), #'<int:id>' converte o id p num
    #Chama a funcao views.delete e passa o numero como parametro (o django injeta automaticamente o id)
    path('update/<int:id>', views.update, name='update'),  # <int:id> captura o número da URL e passa para a view como parametro
    path('tags/', views.tag_list, name='tag_list'),  # lista todas as tags existentes
    path('tags/<int:id>/', views.tag_detail, name='tag_detail'),  # mostra as anotações de uma tag específica
    path('fact/',views.fact, name='fact'),
    path('curtir/<int:id>/',views.curtir,name='curtir'),
]