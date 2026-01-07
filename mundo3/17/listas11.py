# valores = []
# valores.append(5)
# valores.append(9)
# valores.append(4)
# for valor in valores:
#     print(f'{valor}...')
# for c, v in enumerate(valores):
#     print(f'Na posicao {c} encontrei o valor:{v}')

valores = list()
for cont in range(0,5):
    valores.append(int(input(f'Digite o {cont+1} numero: ')))

#Como duplicar uma lista sem unir as duas porque b=a deixa elas com vinculo eterno b = a[:] nao
a = [1,2,3,4]
b = a[:]
b[2] = 8
print(f'Lista a {a}\nLista b {b}')