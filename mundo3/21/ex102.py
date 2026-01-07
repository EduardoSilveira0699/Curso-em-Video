def fatorial(num, show=True):
    '''
    Calcula o fatorial de um numero
    :param num: o numero a ser calcualdo
    :param show: (opcional) Mostrar ou nao a conta
    :return: Valor fatoriald e um numero n.
    '''
    f = 1
    for c in range(num,0,-1):
        if show == True:
            if c > 1:
                print(f'{c}', end='x')
            else:
                print(f'{c}', end='=')
        f*=c
                
    return f

n = int(input('Digite numero: '))
mostrar = str(input('Mostar ou nao a solucao completa: S/N')).upper().strip()[0]
if mostrar == 'S':
    condicao = True
else:
    condicao = False
print(fatorial(n,condicao))