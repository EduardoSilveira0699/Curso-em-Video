frase = '   Curso em Video Python   '

print(frase[1:10])
print(frase[::2])
'''print("""aushuhashuashuashsa
aijsjiasjaisjia
aihsaihsiahsiahsiahsih""")'''
print(frase.count('o'))
print(frase.upper().count('O'))
print(len(frase))
print(len(frase.strip()))
print(frase.replace('Python', 'Eduardo'))
#frase = frase.replace('Python', 'Eduardo') para salvar nova frase
print('Curso' in frase)
print(frase.find('Video'))
print(frase.lower().find('video'))
dividido = frase.split()
print(dividido[0])
print(dividido[0][3])