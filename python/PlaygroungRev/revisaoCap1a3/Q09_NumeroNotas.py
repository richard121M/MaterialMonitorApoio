"""
Questao 09 - Troco em notas
Leia um valor inteiro em reais e imprima 
quantas notas de 50, 20, 10 e 1 são necessárias, 
usando sempre a maior nota possível primeiro.

Divisão inteira dá a quantidade, o resto dá o que sobrou para a próxima nota.
"""

valor = int(input())
n50 = valor//50
n20 = (valor - n50*50)//20
n10 = (valor - n50*50 - n20*20)//10
n01 = (valor - n50*50 - n20*20 - n10*10)

print("50:",n50)
print("20:",n20)
print("10:",n10)
print("1:",n01)