# def leiaint():
#     while True:
#         try:
#             num = int(input('Digite um número inteiro: '))
#             return num  # Retorna se a conversão deu certo
#         except ValueError:
#             print('Entrada inválida, digite um número inteiro!')

# teste = leiaint()
# print(f'Voce digitou {teste}')

def leiaint(msg):
    ok = False
    valor = 0
    while True:
        n = str(input(msg))
        if n.isnumeric():
            valor = int(n)
            ok = True
        else:
            print('Digite um valor valido!')
        if ok:
            break
    return valor

n = leiaint('Digite um numero: ')
print(f'Voce digitou o numero {n}')