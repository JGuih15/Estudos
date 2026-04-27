frase = input('digite uma frase:').lower().strip()

print('A frase tem:{} letras a'.format(frase.count('a')))
print('primeira letra a:{}'.format(frase.find('a') + 1))
print('ultima letra a: {}'.format(frase.rfind('a') + 1))
