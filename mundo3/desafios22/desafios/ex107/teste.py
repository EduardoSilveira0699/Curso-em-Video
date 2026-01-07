import moeda

valor = int(input('Digite um valor: '))
print(f'Aumentando em 10%, temos {moeda.aumentar(valor, 10)}')
print(f'Diminuindo em 10%, temos {moeda.diminuir(valor, 10)}')
print(f'O dobro de {valor}, temos {moeda.dobro(valor)}')
print(f'A metade de {valor}, temos {moeda.metade(valor)}')
