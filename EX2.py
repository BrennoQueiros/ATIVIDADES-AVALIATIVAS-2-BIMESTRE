# Exercício 1132 - Utilizar apenas dois IF e um While  no exercício #

x = int(input())
y = int(input())

# garantir que x <= y usando apenas 1 if
if x > y:
    x, y = y, x

soma = 0
i = x

while i <= y:
    if i % 13 != 0:
        soma += i
    i += 1

print(soma)
