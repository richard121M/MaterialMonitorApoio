"""
Questao 01 - Dentro do intervalo
Leia três inteiros: um valor, um mínimo e um máximo, nessa ordem. Imprima se o valor está dentro do intervalo, incluindo as pontas.

Python aceita comparação encadeada: a <= x <= b.
"""

valor = int(input())
minimo = int(input())
maximo = int(input())

if (valor >= minimo and valor <= maximo):
    print(f"{valor} esta entre {minimo} e {maximo}")
else:
    print(f"{valor} esta fora de {minimo} a {maximo}")

# Decida e imprima