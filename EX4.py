# Exercício 1165 - Usar obrigatoriamente 3 ifs e break no exercício # 

n = int(input())

while n > 0:
    x = int(input())
    primo = True
    i = 2
#Conforme pedido no exercício seguindo a lógica 3 ifs e break
    while True:
        if i * i > x:     # IF 1
            break
        if x % i == 0:    # IF 2
            primo = False
            break
        i += 1

    if primo:             # IF 3
        print(f"{x} eh primo")
    else:
        print(f"{x} nao eh primo")

    n -= 1
