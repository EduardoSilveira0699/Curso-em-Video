pessoas = []
dados = {}
soma_idades = 0

while True:
    dados.clear()
    dados['nome'] = str(input('Nome: '))
    dados['idade'] = int(input('Idade: '))
    dados['sexo'] = str(input('Sexo (M/F): ')).strip().upper()
    soma_idades += dados['idade']
    pessoas.append(dados.copy())
    continuar = str(input('Continuar? S/N: ')).upper().strip()[0]
    if continuar == 'N':
        break

media_idade = soma_idades / len(pessoas)

# Listas pedidas
#mulheres_menores = [p for p in pessoas if p['sexo'] == 'F' and p['idade'] < 18] #list comprehension:
mulheres_menores = []
for p in pessoas:
    if p['sexo'] == 'F' and p['idade'] < 18:
        mulheres_menores.append(p)
#acima_da_media = [p for p in pessoas if p['idade'] > media_idade] #list comprehension:
acima_da_media = []
for p in pessoas:
    if p['idade'] > media_idade:
        acima_da_media.append(p)

# Resultados
print(f'\nNúmero de pessoas cadastradas: {len(pessoas)}')
print(f'Média de idade: {media_idade:.2f} anos\n')

print('Mulheres com menos de 18 anos:')
for m in mulheres_menores:
    print(f"- {m['nome']}, {m['idade']} anos")

print('\nPessoas com idade acima da média:')
for p in acima_da_media:
    print(f"- {p['nome']}, {p['idade']} anos")


# soma_idades = sum(p['idade'] for p in pessoas)
# media_idade = soma_idades / len(pessoas)