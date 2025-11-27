from django.db import models

# Faixas de jiu jitsu
faixa_choices = (
  ('B', 'Branca'),
  ('A', 'Azul'),
  ('R', 'Roxa'),
  ('M', 'Marrom'),
  ('P', 'Preta')
  )

# Classe alunos para ir para o banco de dados 
class Alunos(models.Model):

  nome = models.CharField(max_length=255)
  # nao podem ter mais de uma pessoa com o mesmo email
  email = models.EmailField(unique=True)
  faixa = models.CharField(max_length=1, choices=faixa_choices, default='B')
  data_nascimento = models.DateField(null=True, blank=True)
  
  def __str__(self):
    return self.nome

class AulasConcluidas(models.Model):
  # chave estrangeira para identificar o aluno
  # se excluir o aluno do BD tds os dados dele tambem sao excluidos
  aluno = models.ForeignKey(Alunos, on_delete = models.CASCADE)

  # atualiza a data da ultima alteracao automaticamente
  data = models.DateField(auto_now_add = True)

  #saber quantas aulas o aluno fez naquela faixa
  faixa_atual = models.CharField(max_length = 1, choices = faixa_choices)

  def __str__ (self):
    return self.aluno.nome