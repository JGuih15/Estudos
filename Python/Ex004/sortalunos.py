import random

n1 = str(input('Aluno 1:'))
n2 = str(input('Aluno 2:'))
n3 = str(input('aluno 3:'))
n4 = str(input('aluno 4:'))
listaAlunos = [n1, n2, n3, n4]
aluno =  random.choice(listaAlunos)
ordem = random.sample(listaAlunos, 4)

print('Escolhido:{}'.format(aluno))
print('ordem de apresentação:{}'.format(ordem))
