nomes = []
precos = []
preco_barato = cont_produtos_mil = cont = soma = 0
nome_barato = continuar = ''
while True:
    nome = input('Digite o nome do produto: ')
    preco = float(input('Digite o valor do produto: R$ '))

    nomes.append(nome)
    precos.append(preco)
    soma += preco

    if preco > 1000:
        cont_produtos_mil += 1

    if cont == 0 or preco < preco_barato:
        preco_barato = preco
        nome_barato = nome

    cont += 1
    continuar = str(input('Deseja continuar? S/N')).upper().strip()[0]
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar? S/N')).upper().strip()[0]
    if continuar == 'N':
        break

print(f'Total de gastos: R${soma:.2f}\nTotal de produtos acima de R$1000: {cont_produtos_mil}\nProduto mais barato: {nome_barato}')