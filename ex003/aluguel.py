diasAlugados = int(input('Quantos dias o carro foi alugado?'))
kmRodados = float(input('Quantos kms o carro rodou no periodo alugado?'))

valor = (60 * diasAlugados) + (kmRodados * 0.15)

print('Valor total: {}'.format(valor))