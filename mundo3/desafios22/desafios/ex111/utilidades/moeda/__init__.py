def aumentar(preco, taxa, formato=False):
    res = preco + (preco * taxa/100)
    return res if formato is False else moeda(res)

def diminuir(preco, taxa, formato=False):
    res = preco - (preco * taxa/100)
    return res if formato is False else moeda(res)

def dobro(preco, formato=False):
    res = preco*2
    return res if not formato else moeda(res)

def metade(preco, formato=False):
    res = preco/2
    return res if not formato else moeda(res)

def moeda(preco=0, moeda='R$'):
    return f'{moeda}{preco:>8.2f}'.replace('.',',')

def resumo(preco=0, taxa1=10, taxa2=5 ):
    print('-'*30)
    print('RESUMO DO VALOR'.center(30))
    print('-'*30)
    print(f'Valor analisado: \t{moeda(preco)}')
    print(f'Dobro do valor: \t{dobro(preco,True)}')
    print(f'Metade do valor: \t{metade(preco,True)}')
    print(f'{taxa1}% de aumento: \t{aumentar(preco,taxa1,True)}')
    print(f'{taxa2}% de reducao: \t{diminuir(preco,taxa2,True)}')
    print('-'*30)