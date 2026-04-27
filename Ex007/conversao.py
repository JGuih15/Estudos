numero = int(input('qual numero voce quer converter?'))
x = int(input('1 - Binario, 2 - Octal, 3 - hexadecimal'))
if x==1:
    print('binario de {}:'.format(numero))
    print(bin(numero)[2:])
elif x==2:
    print('Octal de {}:'.format(numero))
    print(oct(numero)[2:])
elif x==3:
    print('Hexadecimal de {}:'.format(numero))
    print(hex(numero)[2:])
else:
    print('resposta invalida')