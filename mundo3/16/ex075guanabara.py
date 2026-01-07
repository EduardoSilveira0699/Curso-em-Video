numeros = (int(input('Digite o primeiro numero: ')),
       int(input('Digite outro numero: ')),
       int(input('Digite mais um numero: ')),
       int(input('Digite o ultimo numero: ')))
print(f'Voce digitou os valores {numeros}')
print(f'O numero 9 apareceu {numeros.count(9)} vezes')
if 3 in numeros:
    print(f'O numero 3 apareceu a primeira vez na posicao {numeros.index(3)}')
else:
    print('Numero 3 nao foi digitado')
print('Os valores pares digitados foram: ', end='')
for n in numeros:
    if n % 2 == 0:
        print(f'{n} ', end=' ')
