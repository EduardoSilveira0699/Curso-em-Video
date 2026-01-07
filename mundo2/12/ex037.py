num = int(input('Digite um numero: '))
base = int(input('Escolha a base para conversao:\n1-Binario\n2-Octal\n3-Hexadecimal\n'))

if base == 1:
    print(f'{num} convertido para binário é {bin(num)[2:]}')
elif base == 2:
    print(f'{num} convertido para octal é {oct(num)[2:]}')
elif base == 3:
    print(f'{num} convertido para hexadecimal é {hex(num)[2:].upper()}')
else:
    print('Opção inválida!')