a = float(input())
b = float(input())
c = float(input())
d = float(input())

soma = a + b + c + d

if (a >= b and a >= c and a >= d):
    soma -= a
elif (b >= a and b >= c and b >= d):
    soma -= b
elif (c >= a and c >= b and c >= d):
    soma -= c
else:
    soma -= d

if (a <= b and a <= c and a <= d):
    soma -= a
elif (b <= a and b <= c and b <= d):
    soma -= b
elif (c <= a and c <= b and c <= d):
    soma -= c
else:
    soma -= d

media = soma/2
print("Media:",media)
if (media >= 7.0):
    print("Aprovado")
else:
    print("Reprovado")