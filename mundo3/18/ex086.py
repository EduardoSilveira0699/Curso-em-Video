numeros = [[],[],[]]
for x in range(0,3):
    for y in range(0,3):
        numeros[x] .append(int(input('Digite os valores:')))

for x in range(0,3):
    print('\n', end='')
    for y in range(0,3):
        print(f'[{numeros[x][y]}]', end='')