def ficha(nome=None, gols=0):
    if nome:
        print(f'Jogador {nome} fez {gols} gols')
    else:
        print(f'Jogador desconhecido fez {gols} gols')

jogador = str(input('Nome do jogador: '))
num_gols = str(input('Numero de gols: '))
if num_gols.isnumeric():
    num_gols = int(num_gols)
else:
    num_gols = 0
ficha(jogador,num_gols)