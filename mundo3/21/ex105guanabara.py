def notas(*num, sit=False):
    '''
    Funcao para analisar notas
    :param num: uma ou mais notas do aluno
    :param sit: valor opcional, indicando se deve ou nao conter a situacao
    :return: dicionario com a situacao do aluno 
    '''
    aluno = dict()
    aluno['quantidade_de_notas'] = len(num)
    aluno['maior_nota'] = max(num)
    aluno['menor_nota'] = min(num)
    aluno['media'] = sum(num)/len(num)

    if sit:
        if aluno['media'] > 7:
            aluno['situacao'] = 'nota boa'
        elif aluno['media'] >= 6:
            aluno['situacao'] = 'nota razoavel'
        else:
            aluno['situacao'] = 'nota ruim'

    return aluno

help(notas)
resultado = notas(10, 5, 6, 7, 8, sit=True)

print("\n📋 RELATÓRIO DO ALUNO")
print(f"Quantidade de notas: {resultado['quantidade_de_notas']}")
print(f"Maior nota: {resultado['maior_nota']}")
print(f"Menor nota: {resultado['menor_nota']}")
print(f"Média: {resultado['media']:.2f}")
if 'situacao' in resultado:
    print(f"Situação: {resultado['situacao'].capitalize()}")
