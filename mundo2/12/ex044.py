preco = float(input('Digite o valor do produto: '))
cond = int(input('Condicao de pagamento:\n1-A vista dinheiro ou cheque\n2-A vista no cartao\n3-2x no cartao\n4-3x ou mais no cartao: '))

if cond == 1:
    print(f'Valor do produto R${preco-(preco*0.10)}')
elif cond == 2:
    print(f'Valor do produto R${preco-(preco*0.05)}')
elif cond == 3:
    print(f'Valor do produto R${preco} em 2x de R${preco/2}')
elif cond == 4:
    parcela = int(input('Digite o numero de parcelas: '))
    preco = preco*1.20
    print(f'Valor do produto R${preco} e sera feito em {parcela}x de {preco/parcela}')
else:
    print('Opcao invalida')