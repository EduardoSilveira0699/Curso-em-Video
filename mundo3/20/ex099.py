def maior(lista):
    num_maior = lista[0]  # Começa com o primeiro elemento da lista
    for i in range(len(lista)):
        if lista[i] > num_maior:
            num_maior = lista[i]
        print(f'{lista[i]} ', end='')
    print(f'\nMaior dos {len(lista)} valores foi o {num_maior}')

num = [5, 7, 9, 3, 2, 4, 5, 8]
maior(num)

def maior_dois(lista):
    if not lista:
        print("Lista vazia. Nenhum valor para comparar.")
        return

    num_maior = lista[0]
    for valor in lista:
        print(f'{valor} ', end='')
        if valor > num_maior:
            num_maior = valor
    print(f'\nMaior dos {len(lista)} valores foi o {num_maior}')

num2 = [50, 70, 90, 30, 20, 40, 50, 80]
maior_dois(num2)
