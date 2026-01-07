from datetime import date
ano = int(input('Digite o ano de nascimeto: '))
idade = (date.today().year)-ano
if idade <= 9 :
    print('mirim')
elif idade <= 14 :
    print('infantil')
elif idade <= 19 :
    print('junior')
elif idade <= 20 :
    print('senior')
else :
    print('master')