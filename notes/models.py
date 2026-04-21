from django.db import models  # base do Django para criar modelos (tabelas no banco)


class Tag(models.Model):  # cada Tag é uma linha na tabela "tag" do banco
    name = models.CharField(max_length=50, unique=True)  # texto curto, único — não pode ter duas tags com o mesmo nome

    def __str__(self):
        return self.name  # define o que aparece quando a tag é exibida no admin ou terminal


class Note(models.Model):  # cada Note é uma linha na tabela "note" do banco
    title = models.CharField(max_length=200)       # título da nota (texto curto)
    content = models.TextField(null=True)           # conteúdo da nota (texto longo, pode ser vazio)
    tag = models.ForeignKey(Tag, on_delete=models.SET_NULL, null=True, blank=True)
    # tag é uma chave estrangeira — guarda o id de uma Tag associada
    # on_delete=SET_NULL: se a tag for apagada, a nota fica sem tag (não é apagada junto)
    # null=True, blank=True: a nota pode existir sem tag

    def __str__(self):
        return f"{self.id}. {self.title}"  # ex: "1. Estudar Django"


class Fact(models.Model):  # modelo auxiliar para fatos/curiosidades
    descricao = models.TextField(max_length=200)   # texto do fato
    curtidas = models.IntegerField(default=0)       # contador de curtidas, começa em 0

    def __str__(self):
        return f"{self.descricao}"
