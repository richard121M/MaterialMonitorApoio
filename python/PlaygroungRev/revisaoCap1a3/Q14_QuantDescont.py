quantidade = int(input())
preco = float(input())

subtotal = quantidade*preco

desconto = 0
if (quantidade >= 10):
    if (quantidade <= 49):
        desconto = 0.05*subtotal
    else:
        desconto = 0.1*subtotal
        
Total = subtotal - desconto
print(f"Subtotal: {subtotal:.2f}")
print(f"Desconto: {desconto:.2f}")
print(f"Total: {Total:.2f}")
