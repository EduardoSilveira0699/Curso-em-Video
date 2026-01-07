#dados = dict()
# dados = {'nome':'Pedro','idade': 25}
# print(dados['nome'])
# print(dados['idade'])
# dados['sexo'] = 'M'
# del(dados['idade']) 

# pessoas = {'nome':'Eduardo','sexo':'M', 'idade': 25}
# print(pessoas)
# print(pessoas['nome'])
# print(pessoas['idade'])
# print(f'O {pessoas["nome"]} tem {pessoas["idade"]} anos.')
# print(pessoas.keys())
# print(pessoas.values())
# print(pessoas.items())
# for k in pessoas.keys():
#     print(k)
# for k in pessoas.values():
#     print(k)
# del pessoas['sexo']
# pessoas['nome'] = 'Odraude'
# pessoas['peso'] = 80
# for k, v in pessoas.items():
#     print(f'{k} = {v}')
brasil = []
estado1 = {'UF':'Rio de Janeiro', 'sigla':'RJ'}
estado2 = {'UF':'Rio Grande do Sul', 'sigla':'RS'}

brasil.append(estado1)
brasil.append(estado2)

print(brasil)
print(brasil[0])
print(brasil[1])
print(brasil[0]['UF'])
