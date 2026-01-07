

def voto(ano):
    from datetime import datetime
    idade = datetime.now().year - ano
    if idade < 16:
        return f'Com {idade} anos o voto e Negado'
    elif idade >= 16 and idade < 18 or idade > 65:
        return f'Com {idade} anos o voto e Opcional'
    else:
        return f'Com {idade} anos o voto e Obrigatorio'

ano_nascimento = int(input('Digite seu ano de nascimento:'))
print(voto(ano_nascimento))
#print(voto(1999))