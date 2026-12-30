idade = int(input())
nota = int(input())
experiencia = input()

condicoes = 0
if (idade >= 20 and idade <= 35):
    condicoes +=1
if (nota >= 80):
    condicoes +=1
if (experiencia == "nao"):
    condicoes +=1

if (condicoes >= 1):
    print("Elegivel")
else:
    print("Nao elegivel")
print("Condicoes:",condicoes)