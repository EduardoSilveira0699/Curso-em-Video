import random
eu = str(input('Digite pedra, papel ou tesoura: ')).upper()
alternativas = ['PEDRA','PAPEL','TESOURA']
pc = alternativas[random.randint(0,2)]
# pc = random.choice(alternativas)

if eu == pc:
        print('Empate.')
elif (eu == 'PEDRA' and pc == 'TESOURA') or \
     (eu == 'PAPEL' and pc == 'PEDRA') or \
     (eu == 'TESOURA' and pc == 'PAPEL'):
     print('Você ganhou!')
else:
        print('Você perdeu.')

print(f'O computador jogou {pc}!')

'''
if eu == pc:
    print('empate')
elif eu == 'PEDRA':
    if pc == 'PAPEL':
        print('voce perdeu')
    else:
        print('voce ganhou')
elif eu == 'PAPEL':
    if pc == 'PEDRA':
        print('voce ganhou')
    else:
        print('voce perdeu')
else:
    if pc == 'PEDRA':
        print('voce perdeu')
    else:
        print('voce ganhou')
'''
