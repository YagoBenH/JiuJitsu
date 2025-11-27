import math

# dicionario para converter as faixas em numerais para a progressao
order_belt = {'Branca': 0, 'Azul': 1, 'Roxa': 2, 'Marrom': 3, 'Preta': 4 }


# Metodo para calcular a progressao de faixas (alteracoes manuais podem ser implementadas)
def calculate_lesson_to_upgrade(n):
  d = 1.47
  k = 30 / math.log(d)
  aulas = k * math.log(n+d)
  return round(aulas)