jogador = {}
jogador['nome'] = str(input('Nome: '))
numero_partidas = int(input('N de partidas: '))

gols = [] 

for i in range(numero_partidas):
    gols.append(int(input(f'Gols na partida {i+1}: ')))

jogador['gols'] = gols 
jogador['total'] = sum(gols)  

print(f'\nO jogador {jogador["nome"]} jogou {numero_partidas} partidas.')
for i, gol in enumerate(gols):
    print(f'Na partida {i+1}, fez {gol} gols.')
print(f'Total de gols: {jogador["total"]}')
