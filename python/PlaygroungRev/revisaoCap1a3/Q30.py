"""
Questao 30 - Conta de energia com bandeira
Leia o consumo em kWh (inteiro) e a bandeira (verde, amarela ou vermelha), nessa ordem.

A tarifa é por faixa:

0.50 por kWh até 100;
0.75 pelos kWh de 101 a 200;
1.10 pelos que passarem de 200.
Sobre esse subtotal incide o adicional da bandeira:

nada no verde;
5% na amarela;
12% na vermelha.
Some ainda uma taxa fixa de 12.00.

Imprima o subtotal, o adicional, a taxa e o total, todos com duas casas.

As faixas são cumulativas: 150 kWh pagam 100 na primeira faixa e 50 
na segunda. A taxa fixa entra depois da bandeira, e não é multiplicada 
por ela.

outro exemplo:
    um consumo de 234 KWh paga 100*0.5 da primera faixa mais 100*0.75 da segunda faixa mais
    34*1.1 da tercceira faixa, o o 34Kwh é 234 menos o minimo da faixa que eh 200
    
"""



consumo = int(input())
bandeira = input()

tarifado = 0

tarifado = 0.5*consumo 
if (consumo >= 101 and consumo <= 200 ):
    tarifado = 0.5*100
    tarifado  += 0.75*(consumo-100)
if (consumo  > 200):
    tarifado = 0.5*100
    tarifado  += 0.75*100
    tarifado += 1.10*(consumo-200)
    
    
Tsubtotal = 0.0
if (bandeira  == "amarela"):
    Tsubtotal = 0.05
if (bandeira  == "vermelha"):
    Tsubtotal = 0.12

print(f"Subtotal: {tarifado:.2f}")
print(f"Bandeira: {(Tsubtotal*tarifado):.2f}")
print("Taxa: 12.00")
print(f"Total: {(tarifado+12.0+Tsubtotal*tarifado):.2f}")