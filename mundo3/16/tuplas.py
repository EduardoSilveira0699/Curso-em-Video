#TUPLAS sao imutaveis
lanche = ('Hamburguer', 'suco', 'pizza', 'pudim')
print(lanche)
print(lanche[1])
print(lanche[-2])
print(lanche[1:3])
print(lanche[2:])
print(lanche[:2])
print(lanche[-3:])
print(sorted(lanche))
#lanche[1] = 'ovo' imutaveis

for comida in lanche:
    print(comida)

for cont in range(0, len(lanche)):
    print(lanche[cont])

for pos, comida in enumerate(lanche):
    print(f'{comida} posicao {pos}')

a = (2,5,4)
b = (5,8,1,2)
c = a+b
print(c)
print(len(c))
print(c.count(5))
print(c.index(5))#primeira ocorrencia
print(c.index(5,2))#depois da primeira ocorrencia

pessoa = ('edaurdo', 25, 'M', 1.80)
print(pessoa)
del(pessoa)

