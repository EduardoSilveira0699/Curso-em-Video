def linha(tam=42):
    return '-'*tam

def cabecalho(txt):
    print(linha())
    print(txt.center(42))
    print(linha())

def leiaint(msg):
    while True:
        try:
            num = int(input('Digite um número inteiro: '))
            return num  # Retorna se a conversão deu certo
        except ValueError:
            print('Entrada inválida, digite um número inteiro!')

def menu(lista):
    cabecalho('Menu Principal')
    c = 1
    for item in lista:
        print(f'{c} - {item}')
        c += 1
    print(linha())
    opc = leiaint('Sua Opcao: ')
    return opc