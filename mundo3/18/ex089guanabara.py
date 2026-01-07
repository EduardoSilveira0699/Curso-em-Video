ficha = list()
while True:
    nome = str(input('Nome: '))
    nota1 = int(input('Nota 1: '))
    nota2 = int(input('Nota 2: '))
    media = (nota1 + nota2)/2

    ficha.append([nome, [nota1,nota2], media])
    resp = str(input('S/N')).upper().strip()[0]
    if resp == 'N':
        break
print(f'{"No.":<4}{"NOME":<10}{"MEDIA":>8}')
print('-'*26)
for i, a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8}')
while True:
    opc = int(input('Digite a opcao(999 interrompe): '))
    if opc == 999:
        break
    if opc <= len(ficha):
        print(f'Notas de {ficha[opc][0]} sao {ficha[opc][1]}')