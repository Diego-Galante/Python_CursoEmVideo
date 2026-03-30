from math import fabs
r1 = float(input('Comprimento da reta em m:'))
r2 = float(input('Comprimento da ret 2 em m:'))
r3 = float(input('Comprimento da reta 3 em m:'))
b = fabs(r3 - r2)
c = r3 + r2
if b < r1 < c and r1 == r2 == r3:
    print('É um triãngulo Equilátero')
elif b < r1 < c and r1== r2 or r1 == r3 or r2 == r3:
    print('É um triângulo Isósceles')
elif b < r1 < c and r1 != r2 != r3 != r1:
    print('É um triãngulo Escaleno')
else:
    print('Não é possível ter um triângulo')