num = 0
cont = 0
soma = 0
num = int(input('Digite numeros interios: '))
while num != 999:
        cont += 1
        soma = soma + num
        num = int(input('Digite numeros interios: '))       
print(f'Voce digitou {cont} numeros e a soma deles e: {soma}')