#o views do projeto
from django.shortcuts import render, redirect  # render: mostra um template HTML | redirect: redireciona para outra rota
from .models import Note, Tag , Fact # Importa os modelos Note e Tag, que representam as tabelas do banco de dados
from django.db.models import Count 

def index(request):
    if request.method == 'POST':
        title = request.POST.get('titulo')    # Pega o valor enviado no campo "titulo" do formulário HTML.
        content = request.POST.get('detalhes')  # Pega o valor enviado no campo "detalhes" do formulário.
        tag_name = request.POST.get('tag', '').strip()  # Pega o nome da tag digitada (remove espaços extras)
        tag = None  # começa sem tag
        if tag_name:  # só cria/busca tag se o usuário digitou alguma coisa
            tag, _ = Tag.objects.get_or_create(name=tag_name)  # busca a tag pelo nome; se não existir, cria uma nova
        Note.objects.create(title=title, content=content, tag=tag)  # Cria uma nova anotação no banco de dados usando o modelo Note.
        return redirect('index')   # Redireciona o usuário para a página "index".(GET)
    else:  # (GET)
        all_notes = Note.objects.all()   # Busca todas as anotações existentes no banco de dados.
        return render(request, 'notes/index.html', {'notes': all_notes})   # Envia a variável "notes" para o HTML contendo todas as anotações.


def update(request, id):
    note = Note.objects.get(id=id)  # busca a nota pelo id passado
    if request.method == 'POST':  # o usuário clicou em "Salvar" no formulário de edição
        note.title = request.POST.get('titulo')
        note.content = request.POST.get('detalhes')
        tag_name = request.POST.get('tag', '').strip()  # Pega o nome da tag digitada
        if tag_name:  # se o usuário digitou uma tag
            tag, _ = Tag.objects.get_or_create(name=tag_name)  # busca ou cria a tag no banco
            note.tag = tag  # associa a tag à nota
        else:
            note.tag = None  # se o campo ficou vazio, remove a tag da nota
        note.save()  # salva as alterações no banco
        return redirect('index')
    # Se NÃO for POST (ou seja, é GET):
    # usuário apenas abriu a página de edição
    return render(request, 'notes/update.html', {'note': note})  # passa a nota atual para o formulário


def delete(request, id):
    note = Note.objects.get(id=id)  # busca a nota pelo id
    tag = note.tag                  # guarda a tag antes de apagar a nota
    note.delete()                   # apaga do banco
    if tag and not Note.objects.filter(tag=tag).exists():  # se a tag ficou sem notas
        tag.delete()                # apaga a tag também
    return redirect('index')        # volta para a página principal


def tag_list(request):
    tags = Tag.objects.annotate(num_notes=Count('note')).filter(num_notes__gt=0)  # busca todas as tags existentes no banco
    return render(request, 'notes/tags.html', {'tags': tags})  # envia a lista de tags para o HTML


def tag_detail(request, id):
    tag = Tag.objects.get(id=id)          # busca a tag pelo id passado na URL
    notes = Note.objects.filter(tag=tag)  # busca todas as notas que possuem essa tag
    return render(request, 'notes/tag_detail.html', {'tag': tag, 'notes': notes})  # envia a tag e as notas para o HTML

def fact(request):
    if request.method=="POST":
        descricao=request.POST.get('descricao')
        Fact.objects.create(descricao=descricao)
        all_facts=Fact.objects.all()
        return redirect('fact')   # redireciona em vez de renderizar
    all_facts=Fact.objects.all().order_by('id') #p garantir ordem
    return render(request,'notes/fact.html',{'fact':all_facts})
def curtir(request, id):
    a=Fact.objects.get(id=id) #pega o objeto
    a.curtidas+=1 # aumenta 1 nas curtidas
    a.save() #salva 
    return redirect('fact') #redireciona
