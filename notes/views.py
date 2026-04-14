from rest_framework.decorators import api_view  # decorator que transforma uma função comum em uma view de API
from rest_framework.response import Response     # devolve dados em JSON (no lugar do render/redirect do Django)
from rest_framework import status                # constantes com os códigos HTTP (ex: status.HTTP_204_NO_CONTENT)
from django.http import Http404                  # erro padrão quando algo não é encontrado no banco
from .models import Note                         # modelo Note do banco de dados
from .serializers import NoteSerializer          # converte o objeto Note em JSON


@api_view(['GET', 'PUT', 'DELETE'])  # aceita GET (ler), PUT (editar) e DELETE (apagar)
def api_note(request, note_id):
    try:
        note = Note.objects.get(id=note_id)  # busca a nota pelo id passado na URL
    except Note.DoesNotExist:
        raise Http404()                      # se não encontrar, retorna erro 404

    if request.method == 'PUT':              # se for PUT, o usuário quer editar a nota
        new_note_data = request.data         # pega os dados enviados no corpo da requisição (dicionário JSON)
        note.title = new_note_data['title']      # atualiza o título com o valor recebido
        note.content = new_note_data['content']  # atualiza o conteúdo com o valor recebido
        note.save()                          # salva as alterações no banco de dados

    if request.method == 'DELETE':           # se for DELETE, o usuário quer apagar a nota
        note.delete()                        # apaga a nota do banco de dados
        return Response(status=status.HTTP_204_NO_CONTENT)  # retorna 204: sucesso sem conteúdo

    # GET e PUT chegam aqui — no GET a nota não foi modificada, no PUT já foi salva acima
    serialized_note = NoteSerializer(note)   # converte o objeto Note em JSON usando o serializer
    return Response(serialized_note.data)    # devolve o JSON como resposta da API


@api_view(['GET', 'POST'])  # aceita GET (listar todas) e POST (criar nova)
def api_notes(request):
    if request.method == 'POST':                      # se for POST, o usuário quer criar uma nova nota
        new_note_data = request.data                  # pega os dados enviados no corpo da requisição
        Note.objects.create(                          # cria a nova nota no banco de dados
            title=new_note_data['title'],
            content=new_note_data['content']
        )

    all_notes = Note.objects.all()                    # busca todas as notas do banco (incluindo a nova, se criada)
    serialized_notes = NoteSerializer(all_notes, many=True)  # many=True indica que é uma lista de objetos
    return Response(serialized_notes.data)            # devolve a lista de notas em JSON
