import time

def contador(inicio, fim, passo):
    if passo == 0:
        passo = 1
    elif passo < 0:
        passo = -abs(passo)
    
    if inicio < fim:
        for i in range(inicio, fim + 1, abs(passo)):
            print(i, end=' ')
            time.sleep(0.25)
    else:
        for i in range(inicio, fim - 1, -abs(passo)):
            print(i, end=' ')
            time.sleep(0.25)
    print()

# Contagem de 1 até 10 de 1 em 1
contador(1, 10, 1)

# Contagem de 10 até 0 de 2 em 2
contador(10, 0, 2)

# Contagem personalizada
inicio = int(input("Início: "))
fim = int(input("Fim: "))
passo = int(input("Passo: "))
contador(inicio, fim, passo)
