"""
Questao 08 - Divisão protegida

Leia dois inteiros. Se o segundo for zero, imprima Divisao por zero. 
Caso contrário, imprima o quociente inteiro e o resto.
"""

a = int(input())
b = int(input())

if (b == 0):
    print("Divisao por zero")
else:
    print("Quociente:", a//b)
    print("Resto:", a%b)