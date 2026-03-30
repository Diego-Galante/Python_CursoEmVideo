v = float(input('Qual a velocidade do carro em km/h:'))
if v <= 80:
    print('Não foi multado')
else:
    multa = v - 80
    print('Sua multa vai custar {:.2f} reais'.format(multa*7))
