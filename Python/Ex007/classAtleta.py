from datetime import datetime

anoDeNasc = int(input('qual sua data de nascimento?'))
anoAtual = datetime.now().year
dif = anoAtual - anoDeNasc

if dif<=9:
    print('MIRIM')
elif dif>9 and dif<=14:
    print('INFANTIL')
elif dif>14 and dif<=19:
    print('JUNIOR')
elif dif>19 and dif<=20:
    print('SENIOR')
else:
    print('master')