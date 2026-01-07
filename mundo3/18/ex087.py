numeros = [[],[],[]]
num = soma_coluna = soma = maior_seg_linha = 0
for x in range(0,3):
    for y in range(0,3):
        num = (int(input(f'Digite os valores da posicao [{x},{y}]:')))
        if num % 2 == 0:
            soma = soma + num
        if y == 2:
            soma_coluna = soma_coluna + num
        if x == 1:
            if num > maior_seg_linha:
                maior_seg_linha = num
        numeros[x].append(num)

for x in range(0,3):
    print('\n', end='')
    for y in range(0,3):
        print(f'[{numeros[x][y]}]', end='')
        
print(f'\nSoma dos pares: {soma}')
print(f'Soma dos valores da terceira coluna:: {soma_coluna}')
print(f'Maior valor da segunda linha: {maior_seg_linha}')
