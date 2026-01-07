import math

num = float(input('digite um numero quebrado'))

print(f'porcao real: {(num-math.trunc(num))}')

print(f'porcao inteira: {math.trunc(num)}')

