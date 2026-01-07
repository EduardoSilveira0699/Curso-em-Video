from random import randint

jogos = []
num_jogos = int(input('Digite o número de jogos: '))

for _ in range(num_jogos):
    jogada = []
    while len(jogada) < 6:
        num_sort = randint(1, 60)
        if num_sort not in jogada:
            jogada.append(num_sort)
    jogada.sort()  # opcional: deixa o jogo em ordem crescente
    jogos.append(jogada[:])

print('-=' * 20)
for i, jogo in enumerate(jogos, 1):
    print(f'Jogo {i}: {jogo}')

