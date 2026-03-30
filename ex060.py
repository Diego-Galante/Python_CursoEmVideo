#print('-----DESCUBRA O FATORIAL-----')
#n1 = int(input('Qual número quer saber:'))
#d = 0
#n = 1
#while d != n1 :
 #   n = (n1 - d) * n
    # d = d + 1
#print('O fatorial de 6 é igual a {}'.format(n))

#JEITO MAIS SIMPLES
n = int(input('Qual o número:'))
c = n
f = 1
while c > 0 :
    print('{}'.format(c), end='')
    print(' x ' if c > 1 else ' = ', end='')
    f = f * c
    c = c - 1
print(f)
