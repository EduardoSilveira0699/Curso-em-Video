#desempacotamento
# def contador(*num):
#     tam = len(num)
#     print(f'Recebi valores de {num} e sao ao todo {tam} numeros')


# contador(1,2,3,4)
# contador(1,2,3)
# contador(1,2)

#listassssss
def dobra(lista):
    pos = 0
    while pos < len(lista):
        lista[pos] *= 2
        pos += 1

valores = [7,2,5,0,4]
print(valores)
dobra(valores)
print(valores)
