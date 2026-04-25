preco = float(input("qual o preço atual?"))
desconto = int(input('qual a porcentagem de desconto'))

desc = (preco/100)* (100 - desconto)

print('Valor final:{:.2f}'.format(desc))
print('Valor reduzido:{:.2f}'.format(preco-desc))