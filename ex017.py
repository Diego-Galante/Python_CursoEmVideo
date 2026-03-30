from math import sqrt
co = float(input('Escreva o comprimento do cateto oposto:'))
ca = float(input('Escreva o comprimento do cateto adjacente:'))
h = sqrt(co**2+ca**2)
print('Tendo um triangulo com catetos iguais a {} e {} sua hipotenusa é igual a {:.1f}'.format(co, ca, h))


