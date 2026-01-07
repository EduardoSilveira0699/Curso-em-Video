from random import randint
numeros = tuple(randint(0, 100) for _ in range(5))
print(f'Números: {numeros}')
print(f'Menor: {min(numeros)}')
print(f'Maior: {max(numeros)}')
