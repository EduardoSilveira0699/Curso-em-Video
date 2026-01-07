dist = float(input('digite a distancia da viagem: '))

if dist <= 200 :
    print(f'Sua passagem custara: R${dist*0.50}')
else:
    print(f'Sua passagem custara: R${dist*0.45}')