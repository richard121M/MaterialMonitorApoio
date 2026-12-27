"""
Questao 10 - Recortes de uma palavra
Leia uma palavra de pelo menos seis letras e imprima, um por linha: as três primeiras letras, 
as três últimas, o miolo (tudo menos a primeira e a última) e a palavra lida de duas em duas letras.

p[inicio:fim] vai do início até imediatamente antes do fim. Omitir um dos lados significa "da ponta".
Um terceiro número é o passo: p[::2] pula de duas em duas.
"""

palavra = input()

print(palavra[:3])
print(palavra[-3:])
print(palavra[1:-1])
print(palavra[::2])