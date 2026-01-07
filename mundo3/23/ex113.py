def leiaint():
    while True:
        try:
            num = int(input('Digite um número inteiro: '))
            return num  # Retorna se a conversão deu certo
        except ValueError:
            print('Entrada inválida, digite um número inteiro!')

def leiaflaot():
    while True:
        try:
            num = int(input('Digite um número real: '))
            return num  # Retorna se a conversão deu certo
        except ValueError:
            print('Entrada inválida, digite um número inteiro!')


teste = leiaint()
teste2 = leiaflaot()
print(f'Voce digitou {teste}')
print(f'Voce digitou {teste2}')