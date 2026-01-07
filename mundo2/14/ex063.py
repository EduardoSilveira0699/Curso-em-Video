n = int(input('Quantos termos da sequência de Fibonacci você quer ver? '))

num1 = 0
num2 = 1
num3 = 0
contador = 0

print('Sequência de Fibonacci:')
while contador < n:
    print(num1, end=' ')
    num3 = num1 + num2
    num1 = num2
    num2 = num3
    #num1, num2 = num2, num1 + num2  sem num3 funciona igual
    contador += 1
