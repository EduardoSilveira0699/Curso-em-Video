pessoas = list()
dado = list()
mais_pesados = list()
mais_leves = list()
peso_maior = peso_menor = c = 0
while True:
# for c in range(0,3):
    dado.append(str(input('Digite o nome: ')))
    dado.append(int(input('Digite o peso: ')))
    pessoas.append(dado[:])
    dado.clear()
    if c == 0:
        mais_pesados.append(pessoas[c][0])
        mais_leves.append(pessoas[c][0])
        peso_maior = pessoas[c][1]
        peso_menor = pessoas[c][1]
    else:
        if pessoas[c][1] == peso_maior:
            mais_pesados.append(pessoas[c][0])
        elif pessoas[c][1] == peso_menor:
            mais_leves.append(pessoas[c][0])
        elif pessoas[c][1] > peso_maior:
            mais_pesados.clear()
            mais_pesados.append(pessoas[c][0])
            peso_maior = pessoas[c][1]
        elif pessoas[c][1] < peso_menor:
            mais_leves.clear()
            mais_leves.append(pessoas[c][0])
            peso_menor = pessoas[c][1]
    c += 1
    continuar = str(input('Deseja continuar? S/N')).upper().strip()[0]
    if continuar == 'N':
        break
print(pessoas)
#print(f'Foram cadastradas {c+1} pessoas.')
print(f'Foram cadastradas {c} pessoas.')

print(f'nomes dos mais pesados: {mais_pesados}')
print(f'nomes dos mais leves: {mais_leves}')