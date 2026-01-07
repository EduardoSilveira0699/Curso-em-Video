estado = dict()
brasil = list()
for c in range(0,3):
    estado['UF'] = str(input('Unidade federativa: '))
    estado['Sigla'] = str(input('Sigla: '))
    brasil.append(estado.copy())
for e in brasil: #laco para lista
    #for k, v in e.items():
        #print(f'O campo {k} tem valor {v}.')
    for v in e.value(): #laco dicionario
        print(v, end=' ')
    print()