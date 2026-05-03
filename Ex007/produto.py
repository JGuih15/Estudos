precoP = float(input('Qual o preco do produto?'))
formaDePag = int(input('1-A vista no dinheiro / 2- A vista no cartao / 3-2X no cartao / 4- 3x ou mais'))

if formaDePag == 1:
    print('{}'.format(precoP*0.9))
elif formaDePag == 2:
    print('{}'.format(precoP*0.95))
elif formaDePag == 3:
    print('{}'.format(precoP))
else:
    print('{}'.format(precoP*1.2))

    