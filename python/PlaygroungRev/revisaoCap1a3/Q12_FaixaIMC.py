peso = float(input())
altura = float(input())


imc = round(peso/(altura ** 2),2)

print("IMC:", imc)
if (imc < 18.5):
    print("Abaixo do peso")
elif (imc < 25.0):
    print("Peso normal")
elif (imc < 30):
    print("Sobrepeso")
else:
    print("Obesidade")