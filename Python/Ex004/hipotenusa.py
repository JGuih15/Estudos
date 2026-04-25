from math import hypot

catOpos = float(input('Digite o cateto oposto:'))
catAdj = float(input('digite o cateto adjascente:'))

hip = hypot(catAdj, catOpos)
# hip = math.sqrt((catOpos**2) + (catAdj ** 2))

print('Hipotenusa = {}'.format(hip))