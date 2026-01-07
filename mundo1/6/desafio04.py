algo = input('Digite algo: ')
print(f'o tipo primitivo e {type(algo)}')
print(f'ele e alfanumerico? {algo.isalnum()}')
print(f'ele e alfabeto? {algo.isalpha()}')
print(f'ele e decimal? {algo.isdecimal()}')
print(f'ele e numerico? {algo.isnumeric()}')
print(f'ele e inteiro? {algo.isdigit()}')
print(f'ele e um identificador válido? {algo.isidentifier()}') # Um identificador válido começa com uma letra (a-z, A-Z) ou sublinhado (_)   
print(f'ele e um titulo {algo.istitle()}') #verifica se uma string está no formato de título, capitalizada
print(f'ele e {algo.isascii()}') #testa se um caractere pode ser representado como um caractere ASCII de 7 bits
print(f'ele e minusculo {algo.islower()}')
print(f'ele e {algo.isprintable()}') #Caracteres imprimíveis são aqueles que ocupam espaço de impressão, incluindo caracteres regulares e espaço, Caracteres de controle, como o \n, não são imprimíveis
print(f'ele e maiusculo {algo.isupper()}')
print(f'ele e so espaco {algo.isspace()}') #se e espacos


