import random

minhaEscolha = int(input('1-tesoura/2-pedra/3-papel'))
escolhaMaquina = random.randint(1, 3)
x = str()

if minhaEscolha == escolhaMaquina:
    print('empate')
elif (minhaEscolha == 1 and escolhaMaquina == 3) or (minhaEscolha == 2 and escolhaMaquina == 1) or (minhaEscolha == 3 and escolhaMaquina == 2):
    if escolhaMaquina == 1:
        x = "tesoura"
    elif escolhaMaquina == 2:
        x = "pedra "
    elif escolhaMaquina == 3:
        x = "papel"
    print('Voce ganhou')
    print(x)
else:
    if escolhaMaquina == 1:
        x = "tesoura"
    elif escolhaMaquina == 2:
        x = "pedra" 
    elif escolhaMaquina == 3:
        x = "papel"
    print('Voce perdeu')
    print(x)

