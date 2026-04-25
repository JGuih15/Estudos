celsius = float(input('Qual a temperatura em celsius?'))

f = (celsius * (9/5)) + 32
# f=((9*celsius)/5) + 32 
k = celsius + 273.15

print('{}ºC equivalem a {}F'.format(celsius,f),end=" ")
print('{}ºC equivalem a {}K'.format(celsius, k))
