from random import choice
a = str(input('Escreva o nome do aluno:'))
b = str(input('Escreva o nome do aluno:'))
c = str(input('Escreva o nome do aluno:'))
d = str(input('Escreva o nome do aluno:'))
lista = [a, b, c, d]
escolhido = choice(lista)
print('O aluno escolhido foi {}'.format(escolhido))


