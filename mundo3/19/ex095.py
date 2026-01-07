jogadores = []

# Cadastro de jogadores
while True:
    jogador = {}
    gols = []
    
    jogador['nome'] = str(input('Nome: '))
    numero_partidas = int(input('N de partidas: '))
    
    for i in range(numero_partidas):
        gols.append(int(input(f'Gols na partida {i+1}: ')))
    
    jogador['gols'] = gols
    jogador['total'] = sum(gols)
    
    jogadores.append(jogador.copy())
    
    continuar = str(input('Continuar? S/N ')).upper().strip()[0]
    if continuar == 'N':
        break

# Exibe tabela resumo
print(f'\n{"Cod":<5}{"Nome":<15}{"Gols":<20}{"Total":<5}')
print('-'*50)
for idx, j in enumerate(jogadores):
    print(f'{idx:<5}{j["nome"]:<15}{str(j["gols"]):<20}{j["total"]:<5}')

# Consulta de detalhes por código
while True:
    print('\nDigite o código do jogador para ver os detalhes (999 para sair).')
    cod = int(input('Código: '))
    
    if cod == 999:
        break
    if cod < 0 or cod >= len(jogadores):
        print('Código inválido. Tente novamente.')
    else:
        print(f'\n--- Detalhes do jogador {jogadores[cod]["nome"]} ---')
        for i, g in enumerate(jogadores[cod]['gols']):
            print(f'  Partida {i+1}: {g} gols')
