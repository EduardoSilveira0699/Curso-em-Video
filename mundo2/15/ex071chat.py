valor = int(input('Quanto deseja sacar: '))

cedulas = [200, 100, 50, 20, 10, 5, 2, 1]

while True:
    if valor == 0:
        break
    for cedula in cedulas:
        if valor >= cedula:
            quantidade = valor // cedula
            valor %= cedula
            print(f'R${cedula} = {quantidade}')
    break  # sai do loop depois de processar todas as cédulas
