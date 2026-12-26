"""
Questao 02 -  Sinal e paridade
Leia um número inteiro e imprima, em uma única linha, se ele é positivo, negativo ou zero,
e se é par ou ímpar, separados por vírgula e espaço.
"""

n = int(input())

Sinal = "zero"
if (n != 0):
    Sinal = "positivo" if n >= 0 else "negativo"
Paridade = "par" if n%2 == 0 else "impar"

print(f"{Sinal}, {Paridade}")