valor = float(input('digite o valor da casa: '))
salario = float(input('digite o seu salario: '))
anos = float(input('digite em quantos anos deseja pagar: '))

mensal = valor/(anos*12)

if mensal <= (salario*0.30):
    print('Emprestimo aprovado')
else:
    print('Emprestimo negado')