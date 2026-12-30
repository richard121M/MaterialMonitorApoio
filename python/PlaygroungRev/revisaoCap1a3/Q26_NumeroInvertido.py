n = int(input())
d1 = n//1000
d2 = (n-d1*1000)//100
d3 = (n-d1*1000-d2*100)//10
d4 = n - d1*1000 - d2*100 - d3*10

invertido = d4*1000+d3*100+d2*10+d1

print("Digitos:",d1,d2,d3,d4)
print("Invertido:",invertido)
if (n == invertido):
    print("capicua")
else:
    print("nao e capicua")