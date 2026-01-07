numeros_por_extenso = (
    'zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis',
    'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze',
    'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito',
    'dezenove', 'vinte'
)

while True:
    numero_usuario = int(input('Digite um numero de 0 a 20: '))
    if 0 <= numero_usuario <= 20:
        print(f'Voce digitou: {numero_usuario}\nPor extenso: {numeros_por_extenso[numero_usuario]}')
        break
    else:
        print('Digite um numero valido!')

