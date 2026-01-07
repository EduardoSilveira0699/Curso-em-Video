num = cont = 0
while True:
    num = int(input('Digite um numero para obter a tabuada, para encerrar digite um numero negativo: '))
    if num < 0:
        print('Encerramos o programa')
        break
    else:
        for i in range(1,11):
            print(f'{num} x {i} = {num*i}\n')
