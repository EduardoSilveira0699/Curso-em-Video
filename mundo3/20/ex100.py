from random import randint

numeros = []
cont = 0
def sorteia(lista):
    print('Os valores da lista:')
    for i in range(5):
        lista.append(randint(0,10))
        print(f'{lista[i]} ', end=' ')
    print()

def soma_par(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma += valor
    print(f'Soma dos pares: {soma}')
    return soma

while True:
    sorteia(numeros)
    stop = soma_par(numeros)
    if stop == 50:
        break
    numeros = []
    cont += 1

print(cont)
    
    