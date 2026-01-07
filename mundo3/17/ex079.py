numeros = []
while True:
    num = int(input('Digite um numero: '))
   
    if num in numeros:
        print('Nao vou adicionar, numero ja existente!')
    else:
        numeros.append(num)
        continuar = str(input('Deseja continuar? S/N')).upper().strip()[0]
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar? S/N')).upper().strip()[0]
    if continuar == 'N':
        break

print(sorted(numeros))  
