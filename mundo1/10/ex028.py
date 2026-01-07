import random

computador = random.randint(0,5)

num = int(input('advinhe o numero entre 0 e 5: '))

if num == computador:
    print('Venceu')
else:
    print('Perdeu')

print(f'Jogador escolheu: {num}\nPc escolheu: {computador}')