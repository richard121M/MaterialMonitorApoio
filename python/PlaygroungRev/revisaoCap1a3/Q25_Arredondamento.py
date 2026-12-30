x = float(input())
print(f"Formatado: {x:.2f}")
arredondado = round(x,2)
print("Arredondado:",arredondado)
dobroOri = 2*x
print(f"Dobro do original: {dobroOri:.4f}")
dobroAre = 2*arredondado
print(f"Dobro do arredondado: {dobroAre:.4f}")