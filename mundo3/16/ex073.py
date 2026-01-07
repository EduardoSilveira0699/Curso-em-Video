clubes_brasileirao_2024 = (
    'Botafogo', 'Palmeiras', 'Flamengo', 'Fortaleza', 'Internacional',
    'São Paulo', 'Corinthians', 'Bahia', 'Cruzeiro', 'Vasco da Gama',
    'Vitória', 'Atlético Mineiro', 'Fluminense', 'Grêmio', 'Juventude',
    'Red Bull Bragantino', 'Athletico Paranaense', 'Criciúma',
    'Atlético Goianiense', 'Cuiabá'
)
print(f'5 primeiros colocados: {clubes_brasileirao_2024[0:5]}')
print(f'4 Ultimos colocados: {clubes_brasileirao_2024[-4:]}')
print(f'Em ordem alfabetica: {sorted(clubes_brasileirao_2024)}')
print(f'O internacional ficou em: {clubes_brasileirao_2024.index('Internacional')+1}')