sexo = input('Digite seu sexo (M/F): ').strip().upper()[0]#peguei so a primera letra
while sexo not in ['M', 'F']:
    sexo = input('Dados invalidos, digite seu sexo (M/F): ').strip().upper()[0]#peguei so a primera letra
print('Sexo válido.')
