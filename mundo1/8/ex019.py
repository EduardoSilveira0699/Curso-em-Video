import random
nomes = []

for i in range (1,5):
    nome = input(f'Digite o nome {i}: ')
    nomes.append(nome)

print(f'Quem vai apagar o quadro vai ser {random.choice(nomes)}')    



