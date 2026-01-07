num1 = int(input('digite o primeiro numero: '))
num2 = int(input('digite o primeiro numero: '))
num3 = int(input('digite o primeiro numero: '))

if num1 > num2 and num1 > num3:
    if num2 < num3:
        print(f'Menor numero: {num2}\nMaior numero: {num1}')
    else:
        print(f'Menor numero: {num3}\nMaior numero: {num1}')
elif num2 > num1 and num2 > num3:
    if num3 < num1:
        print(f'Menor numero: {num3}\nMaior numero: {num2}')
    else:
        print(f'Menor numero: {num1}\nMaior numero: {num2}')
else:
    if num1 < num2 and num1 < num3:
        print(f'Menor numero: {num1}\nMaior numero: {num3}')
    else:
        print(f'Menor numero: {num2}\nMaior numero: {num3}')               

        