nota1 = float(input('Digite sua primeira nota'))
nota2 = float(input('Digite sua segunda nota'))

media = (nota1 + nota2)/2

if media >= 7:
    print("media = {}".format(media))
    print('aprovado')
elif media >= 5 and media <7:
    print("media = {}".format(media))
    print('recuperação')
else:
    print("media = {}".format(media))
    print('reprovado')