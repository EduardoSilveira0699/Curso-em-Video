import random

alunos = []

for i in range (4):
    nome = input(f'digite o {i+1} nome:')
    alunos.append(nome)

random.shuffle(alunos)

for i in range (4):
    print(f'o {i+1} aluno e: {alunos[i]}')

#print("\nOrdem sorteada:")
#for i, nome in enumerate(alunos, start=1):
    #print(f"{i}º aluno: {nome}")