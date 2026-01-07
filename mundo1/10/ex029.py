vel = int(input('digite a valeocidade do carro: '))

if vel > 80:
    print(f'Voce levou uma multa, devera pagar: {(vel-80)*7}')
else:
    print('Voce nao ultrapassou o limite de velocidade, parabens')