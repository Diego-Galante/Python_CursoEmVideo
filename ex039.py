import datetime
a = int(input('Qual ano de nascimento:'))
ah = datetime.date.today().year
#tempo que falta para alistar
ta = 18 - (ah - a)
#tempo que já passou
pa =  (ah - a) - 18
if ah - a < 18:
    print('Você ainda vai se alistar.Faltam {} anos para seu alistamento'.format(ta))
elif  ah - a == 18:
    print('Está no ano do seu alistamento')
else:
    print('Já passou seu tempo do alistamento.Passou {} anos do prazo'.format(pa))