from random import randint
jogo = dict()

jogo['Jogador1'] = randint(1,6)
jogo['Jogador2'] = randint(1,6)
jogo['Jogador3'] = randint(1,6)
jogo['Jogador4'] = randint(1,6)

# ordenado_por_chave = dict(sorted(jogo.items())) #ordenado por chave
# print(ordenado_por_chave)

# ordenado_por_valor = dict(sorted(jogo.items(), key=lambda item: item[1])) #ordenado por valor 
# print(ordenado_por_valor)

# Maior valor primeiro
ordenado_desc = dict(sorted(jogo.items(), key=lambda item: item[1], reverse=True))
cont = 0
for k, v in ordenado_desc.items(): #laco dicionario
       print(f'{cont} lugar: {k} com {v}.')
       cont += 1
print()
