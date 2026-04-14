from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)  # nome da tag, unique=True garante que não existam tags duplicadas no banco
    # define como a tag aparece no admin e no terminal
    def __str__(self):
        return self.name


class Note(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField(null=True)
    tag = models.ForeignKey(Tag, on_delete=models.SET_NULL, null=True, blank=True)  # chave estrangeira: armazena o id da tag associada (pode ser nula)
     # define como a nota aparece no admin e no terminal 
    def __str__(self):
        return f"{self.id}. {self.title}"
#preparacao
class Fact(models.Model):
    descricao=models.TextField(max_length=200)
    curtidas=models.IntegerField(default=0)
    def __str__(self):
        return f"{self.descricao}"
