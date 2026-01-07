frase = str(input("Digite a frase: ")).replace(" ", "").upper()
tamanho = len(frase)
#eh_palindromo = True
#print(tamanho)

'''
for i in range(tamanho // 2):
    if frase[i] != frase[tamanho - 1 - i]:
        #ovoovo
        # 012345
        # tamanho=6-1-indice porque fica 5 na ultima letra
        eh_palindromo = False
        break

if eh_palindromo:
    print("É um palíndromo!")
else:
    print("Não é um palíndromo.")'''

#guabanara
inverso = ''
for letra in range(tamanho-1,-1,-1):#contagem decrescente
    inverso += frase[letra]
if inverso == frase:
    print("É um palíndromo!")
else:
    print("Não é um palíndromo.")
