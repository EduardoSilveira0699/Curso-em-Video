pessoas = []
mais_pesados = []
mais_leves = []
peso_maior = peso_menor = 0

while True:
    nome = str(input('Digite o nome: '))
    peso = int(input('Digite o peso: '))
    
    pessoas.append([nome, peso])
    
    if len(pessoas) == 1:
        peso_maior = peso_menor = peso
        mais_pesados = [nome]
        mais_leves = [nome]
    else:
        if peso > peso_maior:
            peso_maior = peso
            mais_pesados = [nome]
        elif peso == peso_maior:
            mais_pesados.append(nome)
        
        if peso < peso_menor:
            peso_menor = peso
            mais_leves = [nome]
        elif peso == peso_menor:
            mais_leves.append(nome)
    
    continuar = input('Deseja continuar? S/N ').strip().upper()
    if continuar == 'N':
        break

print('-=' * 30)
print(f'Foram cadastradas {len(pessoas)} pessoas.')
print(f'As pessoas mais pesadas ({peso_maior}kg): {mais_pesados}')
print(f'As pessoas mais leves ({peso_menor}kg): {mais_leves}')
