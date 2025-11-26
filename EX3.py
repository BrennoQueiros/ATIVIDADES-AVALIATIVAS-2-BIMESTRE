# Exercício 1153 - Utilizar apenas um While  e não utilizar estrutura condicional no exercício #

n = int(input())
resultado = 1
i = n
#Usando apenas um WHILE conforme foi pedido no exercício
while i > 1:
    resultado *= i
    i -= 1

print(resultado)

