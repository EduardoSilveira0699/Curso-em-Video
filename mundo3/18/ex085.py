numeros = [[], []]  # indice 0 para pares, indice 1 para ímpares

for c in range(7):
    num = int(input('Digite um número: '))
    if num % 2 == 0:
        numeros[0].append(num)
    else:
        numeros[1].append(num)

print('-=' * 30)
numeros[0].sort()
numeros[1].sort()
print(f'Os números pares digitados foram: {numeros[0]}')
print(f'Os números ímpares digitados foram: {numeros[1]}')


