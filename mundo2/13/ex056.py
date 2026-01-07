# Inicializando as listas sem valores fictícios
nomes = []
idades = []
sexo = []

# Entrada de dados
for _ in range(4):
    nomes.append(input('Digite seu nome: ').upper())
    idades.append(int(input('Digite sua idade: ')))
    sexo.append(input('Qual seu sexo: M/F ').upper())

media = sum(idades) / len(idades)
indice_homem_mais_velho = None
idade_homem_mais_velho = -1
cont_mulheres_menores_20 = 0

# Processamento dos dados
for i in range(4):
    if sexo[i] == 'M' and idades[i] > idade_homem_mais_velho:
        idade_homem_mais_velho = idades[i]
        indice_homem_mais_velho = i
    elif sexo[i] == 'F' and idades[i] < 20:
        cont_mulheres_menores_20 += 1

# Saída dos resultados
print(f'Média das idades: {media}')
if indice_homem_mais_velho is not None:
    print(f'O homem mais velho: {nomes[indice_homem_mais_velho]}')
else:
    print("Nenhum homem foi cadastrado.")
print(f'{cont_mulheres_menores_20} mulheres têm menos de 20 anos')


#nome idade sexo
'''nomes = ['','','','']
idades = ['','','','']
sexo = ['','','','']
mais_velho = 0
cont = 0
media = 0
for y in range(0,4):
    nomes[y] = str(input('Digite seu nome: ')).upper
    idades[y] = int(input('Digite sua idade: '))
    sexo[y] = str(input('Qual seu sexo: M/f')).upper

for i in range(0,4):
    media += idades[i]

    if idades[i] > mais_velho and sexo[i] == 'M':
        mais_velho = i
    elif sexo[i] == 'F' and idades[i] < 20:
        cont += 1 

print(f'Media das idades: {media/4}')
print(f'O homem mais velho: {nomes[mais_velho]}')
print(f'{cont} mulheres tem menos de 20 anos')
'''

