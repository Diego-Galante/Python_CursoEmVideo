print('=-'*5,'Progressão','=-'*5 )
p1 = int(input('Qual o primeiro termo da PA:'))
r = int(input('Qual a razão da PA:'))
for c in range(p1, p1 + (10 * r) , r ):
    print(c)