try:
    a = int(input('Digite um numero'))
    b = int(input('Digite um numero'))
    r = a/b
except (ValueError, TypeError):
    print('Nao e possivel dividir numero por zero')
except KeyboardInterrupt:
    print('Usuario preferiu nao informar os dados')
except Exception as erro:
    print(f'Infelizmente tivemos um problema {erro.__class__}!')
else:
    print(f'Resultado e {r}')
finally:
    print('Volte sempre')