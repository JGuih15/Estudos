valorCasa = float(input('qual o valor da casa?'))
salario = float(input('qual o salario do comprador?'))
anosDePag = int(input('serao quantos meses de pagamento?'))
mensalidade = valorCasa/anosDePag

if mensalidade > salario*0.3:
    print('nao aprovado')
else:
    print('aprovado')
