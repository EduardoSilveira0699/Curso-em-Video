a = float(input("Digite o comprimento do lado A: "))
b = float(input("Digite o comprimento do lado B: "))
c = float(input("Digite o comprimento do lado C: "))

if a + b > c and a + c > b and b + c > a:
    print("Os segmentos podem formar um triangulo.")
    if a == b == c:
        print('Triangulo Equilatero')
    elif a == b or a == c or b == c :
        print('Triangulo Isosceles')
    else :
        print('Triangulo escaleno')
else:
    print("Os segmentos nao podem formar um triangulo.")