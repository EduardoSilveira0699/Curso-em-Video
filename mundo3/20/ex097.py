def escreva(txt):
    largura = len(txt) + 4  # 2 espaços extras de cada lado do texto
    print('^' * largura)
    print(f'  {txt}')
    print('^' * largura)

texto = input('Digite um texto ou palavra: ')
escreva(texto)
