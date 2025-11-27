from ninja import Router
from .schemas import AlunosSchema, ProgressoAlunoSchema, AulaRealizadaSchema
from .models import Alunos, AulasConcluidas
from ninja.errors import HttpError
from .graduacao import *
from typing import List
from datetime import date

treino_router = Router()

# Se o status for positivo executar o que estiver abaixo 
@treino_router.post('/', response={200: AlunosSchema})
def criar_aluno(request, aluno_schema: AlunosSchema):

  nome = aluno_schema.dict()['nome']
  email = aluno_schema.dict()['email']
  faixa = aluno_schema.dict()['faixa']
  data_nascimento = aluno_schema.dict()['data_nascimento']

  #  Caso tentem cadastrar o mesmo email por mais de 1 vezes retorna o erro
  if Alunos.objects.filter(email=email).exists():
    raise HttpError(400, "E-mail já cadastrado.")

  aluno = Alunos(nome=nome, 
                email=email, 
                faixa=faixa, 
                data_nascimento=data_nascimento)
  aluno.save()

  return aluno

@treino_router.get('/aluno/', response=List[AlunosSchema])
def listar_alunos(request):
  alunos = Alunos.objects.all()
  return alunos


# Apresentar dados do aluno
@treino_router.get('/progresso_aluno/', response={200: ProgressoAlunoSchema})
def progresso_aluno(request, email_aluno: str):

  aluno = Alunos.objects.get(email=email_aluno)
  faixa_atual = aluno.get_faixa_display()
  n = order_belt.get(faixa_atual, 0)

  # Verificar progressao com a faixa atual
  total_aulas_proxima_faixa = calculate_lesson_to_upgrade(n)
  aulas_concluidas_faixa_atual = AulasConcluidas.objects.filter(aluno=aluno, faixa_atual = aluno.faixa).count()

  restante = max(total_aulas_proxima_faixa - aulas_concluidas_faixa_atual,0)


  return {
    "email": aluno.email,
    "nome":aluno.nome,
    "faixa": faixa_atual,
    "total_aulas":aulas_concluidas_faixa_atual,
    "aulas_necessarias_para_proxima_faixa":restante
  }


#
@treino_router.post('/aula_realizada/', response={200:str})
def aula_realizada(request, aula_realizada:AulaRealizadaSchema):
  qtd = aula_realizada.dict()['qtd']
  email_aluno = aula_realizada.dict()['email_aluno']

  # Caso de erro do usuario/front-end
  if(qtd <= 0):
    raise HttpError(400, "Quantidade de aulas deve ser maior que 0")

  # email eh unico por cadastro entao nao precisaria usar filter
  aluno = Alunos.objects.get(email = email_aluno)

  # salva a quantidade de aulas feitas pelo aluno

  # for _ in range(0, qtd):
  #   ac = AulasConcluidas(
  #     aluno = aluno,
  #     faixa_atual = aluno.faixa
  #   )
  #   ac.save()
  # A diferenca entre esses 2 loops eh que o de baixo usa o sql de uma vez enquanto o de cima sao varias chamadas do sql
  ac = [
    AulasConcluidas(aluno = aluno, faixa_atual = aluno.faixa)
    for _ in range(qtd)
  ]
  AulasConcluidas.objects.bulk_create(ac)


  return 200, f"Presenca em aula marcada para o(a) aluno(a) {aluno.nome}"


# procurar aluno pelo ID
@treino_router.put('/alunos/{aluno_id}', response=AlunosSchema)
def update_aluno(request, aluno_id:int, aluno_data:AlunosSchema):
  aluno = Alunos.objects.get(id=aluno_id)
  idade = date.today() - aluno.data_nascimento

  # print(idade.days//365)

  # Faixas apenas para adultos nao podem ser atribuidas a criancas
  if((idade.days//365) < 18 and aluno_data.dict()['faixa'] in ('A', 'R', 'M', 'P')):
    raise HttpError(400, "Menores de 18 nao podem receber essa faixa!")

  # aluno.nome = aluno_data.dict()['nome']
  # separa em tuplas os elementos de aluno_data
  print(aluno_data.dict().items())
  # {nome:"nome"} -> {attr:value}
  # Atualiza os atributos do aluno especificado
  for attr, value in aluno_data.dict().items():
    if(value):
      setattr(aluno, attr, value)
  
  aluno.save()

  return aluno