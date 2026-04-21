comandos:
.\venv\Scripts\activate 
python manage.py runserver

ESTRUTURA
Arquivo	       Papel
urls.py	      Recebe a URL e direciona para a view certa
views.py	 Lógica — decide o que fazer com a requisição
models.py	 Define a estrutura do banco e faz as queries
serializers.py	 Converte objetos Python em JSON
