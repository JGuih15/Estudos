veloc = float(input('quaL a velocidade?'))
if veloc > 80:
    print('sua multa é de:R${:.2f}'.format((veloc - 80) * 7))

else:
    print('velocidade ok')