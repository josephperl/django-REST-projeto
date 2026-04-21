from rest_framework.decorators import api_view
# @api_view é um "decorator" — envolve a função e adiciona comportamentos automáticos:
# - verifica se o método HTTP usado (GET, POST...) é permitido
# - transforma o request em um objeto do DRF com mais funcionalidades
# - garante que a resposta seja devolvida em JSON

from rest_framework.response import Response
# Response é o objeto de resposta do DRF
# diferente do HttpResponse do Django puro, ele converte automaticamente dicionários Python em JSON

from rest_framework import status
# módulo com constantes dos códigos HTTP
# ex: status.HTTP_204_NO_CONTENT é só o número 204, mas com nome legível

from django.http import Http404
# exceção padrão do Django — quando lançada, devolve automaticamente um erro 404 para quem fez a requisição

from .models import Note          # modelo que representa a tabela de notas no banco
from .serializers import NoteSerializer  # responsável por converter Note em JSON e vice-versa


# -------------------------------------------------------
# FUNÇÃO 1: trata uma nota específica pelo id
# Rota: /notes/<id>/
# Métodos: GET (ler), PUT (editar), DELETE (apagar)
# -------------------------------------------------------

@api_view(['GET', 'PUT', 'DELETE'])
# o decorator define quais métodos HTTP essa função aceita
# se alguém tentar usar POST aqui, o DRF devolve automaticamente erro 405 (método não permitido)

def api_note(request, note_id):
    #  importante!!!: objeto com todas as informações da requisição (método, dados enviados, etc.)
    # note_id: número capturado da URL — ex: /notes/3/ passa note_id=3

    try:
        note = Note.objects.get(id=note_id)
        # tenta buscar no banco a nota com esse id
        # Note.objects é o "gerenciador" do modelo — permite fazer queries no banco
        # .get() busca exatamente um objeto; lança exceção se não encontrar
    except Note.DoesNotExist:
        raise Http404()
        # se a nota não existir no banco, lança 404
        # o Django captura esse erro e devolve a resposta de "não encontrado" automaticamente

    if request.method == 'PUT':
        # PUT significa que o usuário quer editar a nota
        # os novos dados chegam no corpo da requisição em formato JSON

        new_note_data = request.data
        # request.data é um dicionário com os dados enviados
        # ex: {"title": "novo título", "content": "novo conteúdo"}

        note.title = new_note_data['title']      # sobrescreve o título atual
        note.content = new_note_data['content']  # sobrescreve o conteúdo atual
        note.save()
        # .save() envia um UPDATE para o banco de dados salvando as alterações
        # sem o .save() as mudanças existem só na memória e são perdidas

    if request.method == 'DELETE':
        # DELETE significa que o usuário quer apagar a nota

        note.delete()
        # .delete() remove a linha correspondente do banco de dados

        return Response(status=status.HTTP_204_NO_CONTENT)
        # 204 = "deu certo, mas não tenho nada para te devolver"
        # faz sentido no DELETE porque a nota não existe mais — não tem o que serializar

    # GET e PUT chegam até aqui
    # no GET: a nota foi apenas lida, nada foi alterado
    # no PUT: a nota já foi salva acima, agora só devolve o estado atual

    serialized_note = NoteSerializer(note)
    # NoteSerializer converte o objeto Python "note" em um dicionário
    # ex: <Note: 1. Estudar> vira {"id": 1, "title": "Estudar", "content": "..."}

    return Response(serialized_note.data)
    # .data é o dicionário gerado pelo serializer
    # Response converte esse dicionário em JSON e devolve para quem fez a requisição


# -------------------------------------------------------
# FUNÇÃO 2: trata a lista de todas as notas
# Rota: /notes/
# Métodos: GET (listar todas), POST (criar nova)
# -------------------------------------------------------

@api_view(['GET', 'POST'])
def api_notes(request):

    if request.method == 'POST':
        # POST significa que o usuário quer criar uma nova nota
        # os dados da nova nota chegam no corpo da requisição

        new_note_data = request.data
        # dicionário com os dados enviados — ex: {"title": "...", "content": "..."}

        Note.objects.create(
            title=new_note_data['title'],
            content=new_note_data['content']
        )
        # .create() insere uma nova linha no banco de dados
        # equivale a: note = Note(...); note.save()

    all_notes = Note.objects.all()
    # busca todas as notas do banco
    # se veio de um POST, a nova nota já está no banco e aparece aqui também

    serialized_notes = NoteSerializer(all_notes, many=True)
    # many=True indica que o primeiro argumento é uma lista de objetos, não um único objeto
    # sem many=True o serializer esperaria um único Note e quebraria com uma lista

    return Response(serialized_notes.data)
    # devolve a lista completa de notas em JSON
    # ex: [{"id": 1, "title": "..."}, {"id": 2, "title": "..."}, ...]
