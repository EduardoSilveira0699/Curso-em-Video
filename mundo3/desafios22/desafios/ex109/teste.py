import moeda

valor = float(input('Digite um valor: '))
print(f'Aumentando em 10%, temos {(moeda.aumentar(valor, 10, True))}')
print(f'Diminuindo em 10%, temos {(moeda.diminuir(valor, 10, True))}')
print(f'O dobro de {moeda.moeda(valor)}, temos {(moeda.dobro(valor, True))}')
print(f'A metade de {moeda.moeda(valor)}, temos {(moeda.metade(valor, True))}')
