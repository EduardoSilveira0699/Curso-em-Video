cont_duzentos = cont_cem = cont_cinquenta = cont_vinte = cont_dez = cont_cinco = cont_dois = cont_um = 0
valor = int(input('Quanto deseja sacar: '))
while True:
    if valor == 0:
        break
    else:
        if valor > 200:
            cont_duzentos = valor//200
            valor = valor - (cont_duzentos*200)
            print(f'R$200 = {cont_duzentos}')
        elif valor > 100:
            cont_cem = valor//100
            valor = valor - (cont_cem*100)
            print(f'R$100 = {cont_cem}')
        elif valor > 50:
            cont_cinquenta = valor//50
            valor = valor - (cont_cinquenta*50)
            print(f'R$50 = {cont_cinquenta}')
        elif valor > 20:
            cont_vinte = valor//20
            valor = valor - (cont_vinte*20)
            print(f'R$20 = {cont_vinte}')
        elif valor > 10:
            cont_dez = valor//10
            valor = valor - (cont_dez*10)
            print(f'R$10 = {cont_dez}')
        elif valor > 5:
            cont_cinco = valor//5
            valor = valor - (cont_cinco*5)
            print(f'R$5 = {cont_cinco}')
        elif valor > 2:
            cont_dois = valor//2
            valor = valor - (cont_dois*2)
            print(f'R$2 = {cont_dois}')
        else:
            cont_um = valor//1
            valor = valor - (cont_um*1)
            print(f'R$1 = {cont_um}')

