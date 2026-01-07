produtos = (
    'Notebook', 3500.00,
    'Mouse', 80.00,
    'Teclado', 120.00,
    'Monitor', 950.00,
    'Headset', 250.00,
    'pc', 25000.00
)

print('-' * 42)
print(f'{"LISTAGEM DE PRODUTOS":^42}')
print('-' * 42)

for i in range(0, len(produtos), 2):
    nome = produtos[i]
    preco = produtos[i + 1]
    print(f'{nome:.<30} R${preco:>9.2f}')

print('-' * 42)


