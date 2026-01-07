print('Digite numeros para obter a media, o maior e menor no final! ')
continuar = ''
cont = maior = soma = menor = 0
#menor =  float('inf') para n usar isso

while continuar in 'S':
    num = int(input('Digite um numero: '))
    soma = num + soma
    cont += 1
    if cont == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    continuar = input("Digite 'sim' para continuar 'nao' para encerrar: ").upper().strip()[0]

    if continuar == 'S':
        print("Você escolheu continuar.")
    else:
        print("Operação cancelada.")
print(f'Media de todos numeros: {soma/cont}\nMaior: {maior}\nMenor: {menor} ')
