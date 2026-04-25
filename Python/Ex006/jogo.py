import random
import time

num = random.randint(0, 5)

esc = int(input('tente advinhar:'))
print(num)
if esc == num:
    print('parabens vc acertou.')
else:
    print('voce errou')

