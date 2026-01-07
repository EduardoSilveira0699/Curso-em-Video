# 1. Lista de quadrados de números Gera uma lista com os quadrados de números de 1 a 5.
quadrados = [x**2 for x in range(1, 6)]
print(f'Quadrados: {quadrados}')  # Saída: [1, 4, 9, 16, 25]

# 2. Filtrando números pares Cria uma lista apenas com os quadrados de números pares de 1 a 5.
pares_quadrados = [x**2 for x in range(1, 6) if x % 2 == 0]
print(f'Quadrados dos números pares: {pares_quadrados}')  # Saída: [4, 16]

# 3. Transformando strings em maiúsculo Converte todas as palavras da lista para maiúsculas.
palavras = ['python', 'java', 'c++']
maiusculas = [p.upper() for p in palavras]
print(f'Palavras em maiúsculo: {maiusculas}')  # Saída: ['PYTHON', 'JAVA', 'C++']

# 4. Criando um dicionário com números e seus quadrados  Cria um dicionário onde a chave é o número e o valor é o quadrado.
quadrados_dict = {x: x**2 for x in range(1, 6)}
print(f'Dicionário com quadrados: {quadrados_dict}')  # Saída: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# 5. Multiplicação de dois loops (combinando elementos de duas listas) Combina cada número de lista1 com cada número de lista2 e calcula o produto.
lista1 = [1, 2, 3]
lista2 = [4, 5, 6]
produtos = [x * y for x in lista1 for y in lista2]
print(f'Produtos de lista1 e lista2: {produtos}')  # Saída: [4, 5, 6, 8, 10, 12, 12, 15, 18]

# 6. Usando if/else para transformação Se o número for par, adiciona-o à lista, caso contrário, adiciona seu quadrado.
transformados = [x if x % 2 == 0 else x**2 for x in range(1, 6)]
print(f'Transformações com if/else: {transformados}')  # Saída: [1, 2, 9, 4, 25]
