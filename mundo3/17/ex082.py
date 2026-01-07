numeros = []
numeros_pares = []
numeros_impares = []
while True:
    num = int(input('Digite um numero: '))
    numeros.append(num)
    if num % 2 == 0:
        numeros_pares.append(num)
    else:
        numeros_impares.append(num)
    continuar = str(input('Deseja adcionar um numero? S/N')).upper().strip()[0]
    if continuar in 'Nn':
        break
print(f'Numeros: {numeros}')
print(f'Numeros: {numeros_pares}')
print(f'Numeros: {numeros_impares}')