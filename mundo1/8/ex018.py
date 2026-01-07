import math

angulo = int(input('angulo: '))

angulo = math.radians(angulo)

print(f'Seno: {math.sin(angulo):0.2}\nCosseno: {math.cos(angulo):0.2}\nTangente: {math.tan(angulo):0.2}')