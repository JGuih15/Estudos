salario = float(input('Qual o salario atual?'))
aumento = int(input('qual a porcentagem de aumento?'))

final = salario + (salario/100*aumento)

print('salario final:{}'.format(final))