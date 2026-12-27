"""
Questao 06 - Saldo que vai mudando
Leia o saldo inicial (decimal), um depósito, um 
saque e um fator de rendimento, um por linha. Aplique os 
três na ordem, usando +=, -= e *=, e imprima o saldo com duas
 casas depois de cada operação.

s += d é o mesmo que s = s + d, e vale também para -=, *= e /=. Escrever o nome da 
variável uma vez só evita somar na variável errada.
"""

saldo = float(input())
deposito = float(input())
saque = float(input())
fator = float(input())

saldo += deposito
print(f"Apos deposito: {saldo:.2f}")
saldo -= saque
print(f"Apos saque: {saldo:.2f}")
saldo *= fator
print(f"Apos rendimento: {saldo:.2f}")