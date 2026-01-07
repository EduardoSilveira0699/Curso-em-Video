num = soma = cont = 0
while True:
    num = int(input('Digite um valor: '))
    if num == 999:
        break
    else: #nao precisa do else
        soma += num 
        cont += 1
print(f'Soma: {soma}\nCont: {cont}')