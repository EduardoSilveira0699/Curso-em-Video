soma = 0
for i in range(1,500):
    #for i in range(1,501,2):
    if i % 2 == 1 and i % 3 == 0:
        #if i % 3 == 0:
        soma += i
print(f'soma: {soma}') 