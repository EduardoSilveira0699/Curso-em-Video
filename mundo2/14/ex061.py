primeiro_termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razao: '))
decimo = 0
while decimo != 10:
    termo = primeiro_termo + decimo * razao
    print(f'{termo}')
    decimo += 1