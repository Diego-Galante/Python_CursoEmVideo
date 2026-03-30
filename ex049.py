print('=-'*5, 'TABUADA','=-'*5)
n = int(input('Escolha um número:'))
for c in range (0, 11):
    print('{} X {} = {}'.format(c, n, c*n))