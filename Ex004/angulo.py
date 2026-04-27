import math

num = int(input('Digite 1 angulo:'))

cos = math.cos(math.radians(num))
sen = math.sin(math.radians(num))
tg = math.tan(math.radians(num))

print('cosseno: {} \n Seno: {} \n Tangente: {} '.format(cos, sen, tg))