from random import randint

numeros = (randint(0,100),randint(0,100),randint(0,100),randint(0,100), randint(0,100))
print(f'OS valores sorteados foram: ', end='')
for n in numeros:
    print(f'{n} ',end='')
print(f'\nO maior valor sorteado foi: {max(numeros)}')
print(f'O menor valor sorteado foi: {min(numeros)}')
'''
#menor = maior = 0
for i in range(0,len(numeros)):
    if i == 0:
        menor = numeros[i]
        maior = numeros[i]
    else:
        if numeros[i] > maior:
            maior = numeros[i]
        if numeros[i] < menor:
            menor = numeros[i]
print(numeros)
print(f'Menor: {menor}')
print(f'Maior: {maior}')
'''