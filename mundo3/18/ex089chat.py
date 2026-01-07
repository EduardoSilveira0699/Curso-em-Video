alunos = []

while True:
    nome = input('Digite o nome do aluno: ')
    notas = []
    for y in range(2):
        nota = int(input(f'Digite a nota {y + 1}: '))
        notas.append(nota)
    alunos.append([nome, notas[:]])

    continuar = input('Deseja continuar? S/N ').strip().upper()[0]
    if continuar != 'S':
        break

print('-=' * 30)
print('Lista de alunos e notas:')
for aluno in alunos:
    print(f'Aluno: {aluno[0]} - Notas: {aluno[1]}')
