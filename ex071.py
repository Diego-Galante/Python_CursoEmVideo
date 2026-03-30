print('=' * 30)
print('{:^30}'.format('BANCO DI'))
print('=' * 30)
diferença = 0
cinquenta = vinte = dez = um = 0
sobra = 0
valor = int(input('Que valor você quer sacar? R$'))
while True:
     cinquenta = valor//50
     sobra = valor % 50
     vinte = sobra//20
     sobra = valor % 20
     dez = sobra//10
     sobra = sobra % 10
     um = sobra
     sobra = sobra % 1
     if sobra == 0:
         break
if cinquenta != 0 :
    print(f'Total de {cinquenta} cédulas de R$50')
if vinte != 0 :
    print(f'Total de {vinte} cédulas de R$20')
if dez != 0 :
    print(f'Total de {dez} cédulas de R$20')
if um != 0 :
    print(f'Total de {um} cédulas de R$1')
print('=' * 20)
print('Volte sempre ao BANCO DI!')
