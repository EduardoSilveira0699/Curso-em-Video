from datetime import date
maiores = 0
menores = 0
for i in range(0,4):
    ano = int(input('Digite o ano de nascimento: '))
    if ((date.today().year)-ano) >= 18:
        maiores += 1
    else:
        menores += 1

print(f'Maiores: {maiores}')
print(f'Menores: {menores}')