nome = str(input('Digite seu nome(com espaços):'))

nomeC = nome.split()

print('maisculo:', nome.upper())
print('minusculo:', nome.lower())
print('total de letras(sem espaços):', len(nome)-nome.count(" "))
print('nome separada por -:', '-'.join(nomeC))
print('o primeiro nome tem:{} letras'.format(len(nomeC[0])))
