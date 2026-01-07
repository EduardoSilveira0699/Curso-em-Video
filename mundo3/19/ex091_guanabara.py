from random import randint
from operator import itemgetter

jogo = dict()

# Sorteio dos dados
jogo['Jogador1'] = randint(1,6)
jogo['Jogador2'] = randint(1,6)
jogo['Jogador3'] = randint(1,6)
jogo['Jogador4'] = randint(1,6)

# Ordena os jogadores pelo valor sorteado
ranking = sorted(jogo.items(), key=itemgetter(1), reverse=True) 
#itemgetter não funciona com dicionários diretamente (ex: itemgetter('nome') só serve em dicionários dentro de listas).

# Exibe o ranking
print('\nRanking:')
for pos, (jogador, valor) in enumerate(ranking, start=1):
    print(f'{pos}º lugar: {jogador} com {valor}')
