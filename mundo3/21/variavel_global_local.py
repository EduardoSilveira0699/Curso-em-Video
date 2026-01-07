def teste(num):
    global a
    # a = 4 # local
    b = num # local
    c = 5 # local
    print(f'A dentro {a}')
    print(f'B dentro {b}')
    print(f'C dentro {c}')

a = 7 # global
teste(a)
print(f'A fora {a}')