valores = []
for cont in range(0,5):
    valores.append(int(input(f'Digite o {cont+1} numero: ')))
    
# maior = max(valores)
# menor = min(valores)
posicoes_maiores = []
posicoes_menores = []

for i, c in enumerate(valores):
    if c == max(valores):
        posicoes_maiores.append(i)
    if c == min(valores):
        posicoes_menores.append(i)

print(f'O numero {max(valores)} foi digitado nas posicoes {posicoes_maiores}')
print(f'O numero {min(valores)} foi digitado nas posicoes {posicoes_menores}')


