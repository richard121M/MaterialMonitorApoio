palavra = input()
vogaisMa = ["A","E","I","O","U"]
vogaisMe = ["a","e","i","o","u"]

primeiraLetra = palavra[0]
if ( (primeiraLetra in vogaisMa) or (primeiraLetra in vogaisMe) ):
    print("vogal")
else:
    print("consoante")

if ( ("z" in palavra) or ("Z" in palavra) ):
    print("tem z")
else:
    print("sem z")

print(palavra.upper())