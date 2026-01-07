print('Bem-vindo à calculadora do Eduardo!\n')

num1 = int(input('Digite o primeiro número: '))
num2 = int(input('Digite o segundo número: '))

opcao = 0

while opcao != 5:
    print('\nMenu:')
    print('[1] Somar')
    print('[2] Multiplicar')
    print('[3] Maior')
    print('[4] Novos números')
    print('[5] Sair do programa')
    opcao = int(input('Digite sua opção: '))

    if opcao == 1:
        print(f'{num1} + {num2} = {num1 + num2}')
    elif opcao == 2:
        print(f'{num1} * {num2} = {num1 * num2}')
    elif opcao == 3:
        if num1 > num2:
            print(f'{num1} é maior que {num2}')
        elif num2 > num1:
            print(f'{num2} é maior que {num1}')
        else:
            print('Os dois números são iguais.')
    elif opcao == 4:
        num1 = int(input('Digite o novo primeiro número: '))
        num2 = int(input('Digite o novo segundo número: '))
    elif opcao == 5:
        print('Encerrando o programa. Até logo!')
    else:
        print('Opção inválida!')