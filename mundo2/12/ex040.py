nota1 = float(input('digite a primeira nota: '))
nota2 = float(input('digite a segunda nota: '))
media = (nota1+nota2)/2
if media < 5 :
    print('reprovado')
elif 5 < media < 6.9 :
    print('recuperacao')
else:
    print('aprovado')