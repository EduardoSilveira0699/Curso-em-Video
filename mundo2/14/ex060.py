num = int(input('Digite um numero para obter o fatorial: '))
resultado = 1
while num > 0:
    print(f'{num}', end='')
    print(f' x ' if num > 1 else '', end='')
    #print(f'Resultado: {resultado}')
    #print(f'numero: {num}')
    resultado = resultado * num
    num -= 1
    
print(f' = {resultado}')

#from math import factorial
#n=int...
#f=factorial(n)
#print...