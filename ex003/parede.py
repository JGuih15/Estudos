largura = float(input('qual a largura da parede?'))
altura = float(input('qual a altura da parede?'))

area = largura * altura 
baldes = area / 2

print('Area: {}'.format(area))
print('serão necessarios {} baldes nessa parede'.format(baldes))