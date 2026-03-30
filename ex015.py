km = float(input('Quantos km foram percorridos?'))
dias = int(input('Quantos dias você ficou com o carro?'))
pagar = (dias * 60) + (km * 0.15)
print('O total a pagar é de R${:.2f}'.format(pagar))
