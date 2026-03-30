import math
r1 = float(input('digite o comprimento da primeira reta:'))
r2 = float(input('digite o comprimento da segunda reta:'))
r3 = float(input('digite o comprimento da segunda reta:'))
b = math.fabs(r3 - r2)
c = r3 + r2
if b < r1 <c :
    print('É possivel ter um triângulo')
else :
    print('Não é possível ter um triângulo')
