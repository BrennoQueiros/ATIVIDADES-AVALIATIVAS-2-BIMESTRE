# Exercício 1118 - Usar obrigatoriamente apenas While no exercício # 

while True:
    # leitura de duas notas válidas
    count = 0
    soma = 0.0

    while count < 2:
        n = float(input())
        if 0 <= n <= 10:
            soma += n
            count += 1
        else:
            print("nota invalida")

    media = soma / 2
    print(f"media = {media:.2f}")

    # pergunta se deseja realizar um novo cálculo ou não ! 
    print("novo calculo (1-sim 2-nao)")
    x = int(input())

    while x != 1 and x != 2:
        print("novo calculo (1-sim 2-nao)")
        x = int(input())

    if x == 2:
        break