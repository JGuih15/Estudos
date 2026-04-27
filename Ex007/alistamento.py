from datetime import datetime

anoDeNasc = int(input('Qual seu ano de nascimento?'))
hoje = datetime.now()
dataDeNasc = datetime(anoDeNasc, 1, 1)
dif = dataDeNasc - hoje
totalDeDias = dif.days

anos = totalDeDias//365
meses = (totalDeDias%365)//30
dias = (totalDeDias%365)%30

if anos>18:
    print('ainda nao esta na hora')
    data_alistamento = datetime(anoDeNasc + 18, 1, 1)
    falta = data_alistamento - hoje
    totalFalta = falta.days
    anosF = totalFalta//365
    mesesF = (totalFalta%365)//30
    diasF = (totalFalta%365)%30
    print('faltam {} dias, {} meses, {} anos'.format(diasF, mesesF, anosF))

elif anos<18:
    print('voce ja deveria ter se alistado')
    data_alistamento = datetime(anoDeNasc + 18, 1, 1)
    sobra = hoje - data_alistamento
    totalSobra = sobra.days
    anosS = totalSobra//365
    mesesS = (totalSobra%365)//30
    diasS = (totalSobra%365)%30
    print('Passou {} dias, {} meses, {} anos'.format(diasS, mesesS, anosS))
else:
    print('ta na hora de alistar')