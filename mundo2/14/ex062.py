primeiro_termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razao: '))
mostrar_mais = True
contador = 0
quantidade_termos = 10

while mostrar_mais != False:
    if contador < quantidade_termos:
        termo = primeiro_termo + contador * razao
        print(f'{termo}')
        contador += 1
    if contador == quantidade_termos:
        mostrar_mais = False
        quantidade_termos += int(input('Quantos termos a mais voce deseja ver? '))
        if quantidade_termos > contador:
            mostrar_mais = True
print('Fim')