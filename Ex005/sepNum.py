num = int(input('digite 1 numero de 0 ate 9999:'))


print('unidade: {}'.format(num % 10))
print('dezena: {}'.format((num // 10) % 10))
print('centena: {}'.format((num // 100) % 10))
print('milhar: {}'.format((num // 1000) % 10))


#print("Unidade:{}".format(num[len(num)-1]))
#print('dezena:{}'.format(num[len(num)-2]))
#print('centena:{}'.format(num[len(num)-3]))
#print('mihar:{}'.format(num[len(num)-4]))



