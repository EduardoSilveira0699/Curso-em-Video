for c in range(0,6):
    print(f'{c}')

for c in range(6,0,-1):
    print(f'{c}')

for c in range(0,7,2):
    print(f'{c}')

n = int(input('digite um numero'))

for c in range(0,n+1):
    print(f'{c}')

inicio = int(input('inicio: '))
fim = int(input('final: '))
passo = int(input('passo: '))

for c in range (inicio, fim+1, passo):
    print(f'{c}')

s = 0

for c in range(0,4):
    n = int(input('valor: '))
    s += n

print(s)