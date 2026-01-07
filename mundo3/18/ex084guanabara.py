temp = []
princ = []
mai = men = 0
while True:
    temp.append(str(input('Nome: ')))
    temp.append(int(input('Peso: ')))
    if len(princ) == 0:
        mai = men = temp[1]
    else:
        if temp[1] > mai:
            mai = temp[1]
        if temp[1] < men:
            men = temp[1]
    princ.append(temp[:])
    temp.clear()
    resp = str(input('Continuar? S/N'))
    if resp in 'Nn':
        break

print(f'Os dados foram: {princ}')
print(f'Quantas pessoas foram cadastradas: {len(princ)}')
print(f'Maior peso {mai}kg, Peso de: ', end='')
for p in princ:
    if p[1] == mai:
        print(f'{p[0]} ')
print(f'Menor peso {men}kg, Peso de: ', end='')
for p in princ:
    if p[1] == men:
        print(f'{p[0]} ')