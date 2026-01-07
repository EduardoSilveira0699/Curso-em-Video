import moeda

valor = float(input('Digite um valor: '))
print(f'Aumentando em 10%, temos {moeda.moeda(moeda.aumentar(valor, 10))}')
print(f'Diminuindo em 10%, temos {moeda.moeda(moeda.diminuir(valor, 10))}')
print(f'O dobro de {moeda.moeda(valor)}, temos {moeda.moeda(moeda.dobro(valor))}')
print(f'A metade de {moeda.moeda(valor)}, temos {moeda.moeda(moeda.metade(valor))}')
