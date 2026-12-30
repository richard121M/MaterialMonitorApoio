total = int(input())
DiaEmSegudos = 1*24*60*60
dias = total//DiaEmSegudos

horas = (total-dias*24*60*60)//3600
minutos = (total-dias*24*60*60-horas*60*60)//60
segundos = total- dias*24*60*60 - horas*60*60 - minutos*60

if (dias == 1):
    print(f"{dias} dia, ", end="")
elif (dias >1):
    print(f"{dias} dias, ", end="")
    
print(f"{horas}:{minutos:02}:{segundos:02}")