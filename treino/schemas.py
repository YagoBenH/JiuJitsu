from ninja import ModelSchema, Schema
from .models import Alunos
from typing import Optional

#ninja eh mais novo e menos veboso
class AlunosSchema(ModelSchema):
  class Meta:
    model = Alunos
    fields = ['nome', 'email', 'faixa', 'data_nascimento']

# tentativas de update com data sendo opcional
# class UpdateAlunoSchema(Schema):
#   data_nascimento : Optional[str]
#   class Meta:
#     model = Alunos
#     fields = ['nome', 'email', 'faixa', 'data_nascimento']
  # nome:Optional[str]
  # email:Optional[str]
  # faixa:Optional[str]
  # data_nascimento:Optional[str]

class ProgressoAlunoSchema(Schema):
  email: str
  nome: str
  faixa: str
  total_aulas: int
  aulas_necessarias_para_proxima_faixa: int



class AulaRealizadaSchema(Schema):
  qtd:Optional[int]=1
  email_aluno:str