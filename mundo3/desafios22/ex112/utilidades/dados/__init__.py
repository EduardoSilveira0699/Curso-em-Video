def leia_dinheiro(msg):
    valido = False
    while not valido:
        entrada = str(input(msg))
        if entrada.isalpha():
            print(F'ERRO {entrada} e um valor invalido!')
        else:
            valido = True
            return float(entrada)