km = float(input('Quantos km tem a viagem?'))
if km <= 200 :
    print('o valor da passagem é {:.2f}'.format(km*0.5))
else:
    print('O valor da passagem é {:.2f}'.format(km*0.45))