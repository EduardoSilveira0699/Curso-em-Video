maior = 0
menor = float('inf')
for i in range(0,5):
    peso = float(input('Digite o peso'))
    if peso > maior:
        maior = peso
    else:
        if menor > peso:
            menor = peso

print(f'Maior peso: {maior} e menor peso: {menor}')