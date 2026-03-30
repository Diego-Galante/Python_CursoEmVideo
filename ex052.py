print('=-' * 5, 'Número primo', '=-' * 5)
n = int(input('Qual número quer verificar:'))
divisores = 0
for c in range (1, n + 1 ):
    if n % c == 0:
        divisores = divisores + (n % c == 0)
if divisores == 2:
    print('É primo')
else:
    print('não é primo')
