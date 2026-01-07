import random

computador = random.randint(0,10)
cont = 0
num = int(input('advinhe o numero entre 0 e 10: '))

while num != computador:
        cont += 1 
        if num > computador:
                print('Um pouco menos')
        else:
                print('Um pouco mais')
        num = int(input('Tente novamente: '))

print(f'Jogador escolheu: {num} na {cont} jogada\nPc escolheu: {computador}')
