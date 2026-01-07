idades = []
sexos = []
cont_mulheres_menores = cont_homens = cont_idade = cont = 0

while True:
    idades.append(int(input('Digite a idade: ')))
    sexos.append(str(input('Digite o sexo: M/F')).upper().strip()[0])

    if idades[cont] >= 18:
        cont_idade += 1

    if sexos[cont] == 'M':
        cont_homens += 1
    elif sexos[cont] == 'F' and idades[cont] < 18:
        cont_mulheres_menores += 1

    cont += 1
    continuar = str(input('Deseja continuar? S/N')).upper().strip()[0]
    if continuar == 'N':
        break

print(f'Pessoas maiores: {cont_idade}')
print(f'Homens: {cont_homens}')
print(f'Mulheres menores: {cont_mulheres_menores}')