total = int(input())
n = int(input())
    
if (n > 0):
    
    parcelas = total//n
    ultima = total - (n-1)*parcelas
    
    print("Parcela:", parcelas)
    print("Ultima:", ultima)
    print(f"Soma: {(n-1)} x {parcelas} + {ultima} = {total}")
else:
    print("Parcelas invalidas")