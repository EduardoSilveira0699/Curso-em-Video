numeros = []
while True:
    numeros.append(int(input('Digite o numero: ')))
    continuar = str(input('Deseja adcionar um numero? S/N')).upper().strip()[0]
    if continuar in 'Nn':
        break
print(f'Foram digitados {len(numeros)} numeros!')
numeros.sort(reverse=True)
print(f'Ordem decrescente: {numeros}')
if 5 in numeros:
    print(f'O numero 5 faz parte da lista')
else:
    print('O numero 5 nao foi digitado')