nome = input('digite seu nome')
#eu fiz
quantidade = len(nome.split())
print(f'primeiro nome: {nome.split()[0]}\nultimo nome: {nome.split()[quantidade-1]}')
#ajuda do chat
#nome = input('Digite seu nome: ')

print(f'Primeiro nome: {nome.split()[0]}')
print(f'Último nome: {nome.split()[-1]}')#[-1] acessa o último item da lista, independentemente do tamanho.

'''
n = str(input('digite o nome completo'))
nome = n.split()
print(nome[0])
print(nome[len(nome)-1])
'''


