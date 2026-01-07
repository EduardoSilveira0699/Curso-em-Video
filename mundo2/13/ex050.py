soma = 0
for i in range(0,6):
    num = int(input(f'digite o {i+1} numero de 6: '))
    if num % 2 == 0:
        soma += num
print(soma)