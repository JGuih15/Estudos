frase = input('qual a frase?')
junto = ""

for letra in frase:
    if letra != " ":
        junto += letra

inv = ""
for c in range(len(junto)-1, -1, -1):
    inv += junto[c]

if inv.lower() == junto.lower():
    print('E um palindromo')
else:
    print('nao e um palindromo')