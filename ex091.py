'''Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios. Guarde esses resultados em um dicionário em Python. No final, coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.'''

# PASSO 1: Importar biblioteca random e criar 4 jogadores.
# PASSO 2: Fazer com que os 4 jogadores joguem um numero aleatório entre 1 e 6 e armazenar em um dicionario.
# PASSO 3: colocar o dicionario em ordem do jogador com numero mais alto ao mais baixo.

from random import randint
from time import sleep

# Dicionario com 4 jogadores sendo sorteado um numero entre 1 e 6 em cada um.
jogadores = {
    'jogador1' : randint(1, 6),
    'jogador2' : randint(1, 6),
    'jogador3' : randint(1, 6),
    'jogador4' : randint(1, 6)
}

# loop que mostra de forma visual o que cada jogador tirou no dado
print('Valores sorteados: ')
for key, value in jogadores.items():
    print(f'{key} tirou {value} no dado.')
    sleep(1)

# Segundo dicionario ordenado de forma inversa, usando key pegando de referencia a posição 1 e usando como criterio para ordenação.
ranking = sorted(jogadores.items(), key=lambda item: item[1], reverse=True)

print('-=' * 30)

for posicao, valor in enumerate(ranking):
    print(f'{posicao + 1}° lugar {valor[0]} tirou {valor[1]}!')
    sleep(1)
