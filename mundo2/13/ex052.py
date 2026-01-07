num = int(input("Digite um número: "))

if num <= 1:
    print(f"{num} não é primo (por definição).")
elif num == 2:
    print("2 é primo (único número par primo).")
else:
    eh_primo = True
    for i in range(2, int(num ** 0.5) + 1):
        print(i) #Porque se um número não tem divisores menores ou iguais à sua raiz quadrada, então não terá nenhum outro divisor além de si mesmo e do 1.
        if num % i == 0:
            eh_primo = False
            break
    
    if eh_primo:
        print(f"{num} é primo.")
    else:
        print(f"{num} não é primo.")
