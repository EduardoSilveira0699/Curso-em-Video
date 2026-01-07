from datetime import datetime
cadastro = dict()
cadastro['nome'] = str(input('Nome: '))
ano = int(input('Ano de nascimento: '))
cadastro['idade'] = datetime.now().year - ano
cadastro['ctps'] = int(input('Numero da CTPS: '))
if cadastro['ctps'] != 0:
    cadastro['contratacao'] = int(input('Ano de contratacao: '))
    cadastro['salario'] = int(input('Salario: '))
    cadastro['aposentadoria'] = cadastro['idade'] + (35 - (datetime.now().year - cadastro['contratacao']))

print(cadastro)    
for k, v in cadastro.items(): #laco dicionario
       print(f'{k}: {v}.')
       