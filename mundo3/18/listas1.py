# teste = list()
# teste.append('Eduardo')
# teste.append(25)
# galera = list()
# galera.append(teste[:])
# teste[0] = 'mariana'
# teste[1] = 22
# galera.append(teste[:])
# print(galera)

# galera = [['Eduardo', 25],['Mariana', 22],['Dudu', 25],['Mari', 22]]

# print(galera[0][0])
# for p in galera:
#     print(f'Nome: {p[0]}\nIdade: {p[1]}')

galera = list()
dado = list()
totmai = totmen = 0
for c in range(0,3):
    dado.append(str(input('Digite o nome: ')))
    dado.append(int(input('Digite a idade: ')))
    galera.append(dado[:])
    dado.clear()
print(galera)

for i in galera:
    if i[1] >= 18:
        print(f'{i[0]} e maior de idade.')
        totmai += 1
    else: 
        print(f'{i[0]} e menor de idade.')
        totmen += 1 
print(f'Tem {totmai} maiores de idade e {totmen} menores de idade')