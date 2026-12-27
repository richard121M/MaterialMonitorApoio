"""
Questao 05 - Média ponderada
Leia duas notas e dois pesos, nessa ordem, uma por linha. Imprima a média ponderada com duas casas decimais.

A média ponderada é a soma de nota vezes peso, dividida pela soma dos pesos.
"""

n1 = float(input())
n2 = float(input())
p1 = float(input())
p2 = float(input())

media = (n1*p1 + n2*p2)/(p1+p2)
print(f"Media ponderada: {media:.2f}")