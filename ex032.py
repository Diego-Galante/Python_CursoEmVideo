from datetime import date
a = int(input('Qual o ano quer analisar?Coloque zero para saber o atual:'))
if a == 0:
    a =date.today().year
if a % 4 == 0 and a % 100 != 0:
    print('{} é bissexto'.format(a))
else :
    print('{} não é bissexto'.format(a))