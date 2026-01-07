import random

cont = 0
resultado = 0

while True:
    computador = random.randint(1,2)
    jogada_jogador = str(input('Par ou Impar: ')).upper().strip()[0]
    numero_jogador = int(input('Digite numeros pares ou impares: '))
    resultado = computador + numero_jogador

    print(f'Jogador {numero_jogador}\nPC: {computador}\nResultado: {resultado}')

    if jogada_jogador == 'P' and resultado % 2 == 0:
        print('Voce ganhou 1 rodada')
        cont += 1
    elif jogada_jogador == 'I' and resultado % 2 == 1:
        print('Voce ganhou 1 rodada')
        cont += 1
    else:
        print('Voce perdeu')
        break
