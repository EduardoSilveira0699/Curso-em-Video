primeiro_termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razao: '))

for i in range(0,10):
    termo = primeiro_termo + i * razao
    print(f'{termo}-')

#guanabara
primeiro_termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razao: '))
decimo = primeiro_termo + (10-1) * razao

for c in range(primeiro_termo, decimo + razao, razao):
    print(f'{c} ')