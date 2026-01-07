def ajuda(msg):
    help(msg)


def titulo(txt):
    largura = len(txt) + 4  # 2 espaços extras de cada lado do texto
    print('=' * largura)
    print(f'  {txt}')
    print('=' * largura)


comando = ''
while True:
    titulo('Sistema de ajuda PyEduardo')
    comando = str(input('Digite a funcao ou a bibliteca\nDigite FIM para finalizar'))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)

