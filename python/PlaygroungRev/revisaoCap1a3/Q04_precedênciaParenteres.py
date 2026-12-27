"""
Questao 04 - Precedência na prática
Leia três inteiros a, b e c. Imprima o valor de a + b * c ** 2 e 
o valor de (a + b) * c ** 2, e depois se os dois são iguais.

A potência resolve antes da multiplicação, que resolve antes da soma.
"""

a = int(input())
b = int(input())
c = int(input())

f = a + b * c ** 2
g = (a + b) * c ** 2

print("Sem parenteses:",f)
print("Com parenteses:",g)

difere = "iguais" if f == g else "diferentes"
print(difere)