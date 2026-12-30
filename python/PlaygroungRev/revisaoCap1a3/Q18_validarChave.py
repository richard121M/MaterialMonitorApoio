produto = {}
produto['nome'] = input()
produto['quantidade'] = int(input())
produto['preco'] = float(input())
chave = input()

texChave = "Nao informado"
if (chave in produto):
    texChave = produto[chave]    

print(f"Nome: {produto['nome']}")
print(f"Quantidade: {produto['quantidade']}")
print(f"Preco: {produto['preco']:.2f}")
print(f"{chave}: {texChave}")