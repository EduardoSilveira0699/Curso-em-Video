salario = float(input('digite seu salario: '))

if salario > 1250:
    print(f'Seu novo salario com 10% de aumento: {salario*1.10}')
else:
    print(f'Seu novo salario com 15% de aumento: {salario*1.15}')