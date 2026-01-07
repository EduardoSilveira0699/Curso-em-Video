valores = []
for cont in range(0,5):
    num = int(input(f'Digite o {cont+1} numero: '))
    if cont == 0 or num > valores[-1]:#ultimo elemento -1
        valores.append(num)
        print('Adicionado no final da lista!')
    else:
        pos = 0
        while pos < len(valores):
            if num <= valores[pos]:
                valores.insert(pos, num)
                print(f'Adicionado na posicao {pos} da lista!')
                break
            pos += 1        
print(valores)