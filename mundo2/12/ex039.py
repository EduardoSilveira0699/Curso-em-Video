from datetime import date
ano = int(input('Digite seu ano de nescimento: '))
atual = date.today().year
if atual-ano < 17:
    print(f'voce nao pode se alistar faltam {18-(atual-ano)} anos')
elif atual-ano == 18:
    print('hora de se alistar')
else:
    print('passou da hora de se alistar')


