numeros = tuple(int(input('Digite um numero: ')) for _ in range(4))
#pares = [n for n in numeros if n % 2 == 0]

        
print(f'O numero 9 apareceu {numeros.count(9)} vezes')
print(f'O numero 3 apareceu a primeira vez em {numeros.index(3)}')
#print(f'Os pares sao: {pares}')
print(f'Os numeros pares foram: ', end='')

for i in range(0, len(numeros)):
    if numeros[i] % 2 == 0:
        print(f'{numeros[i]}', end=' ')