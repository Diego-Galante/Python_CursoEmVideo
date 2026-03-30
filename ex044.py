v = float(input('Qual o preço do produto a ser analisado:'))
c = int(input('Qual a forma de pagamento?'
              '\nDigite 0 para dinheiro/cheque'
              '\nDigite 1 para à vista no cartão'
              '\nDigite 2 para 2x no cartão'
              '\nDigite 3 para 3x ou mais no cartão'
              '\n----------->'))
if c == 0:
    print('O valor a ser pago será {:.2f}'.format(v*(90/100)))
elif c == 1:
    print('O valor a ser pago será {:.2f}'.format(v*(95/100)))
elif c == 2:
    print('O valor a ser pago será {:.2f}'.format(v))
else:
   pa = int(input('em quantas parcelas?'))
   print('O valor a ser pago será {:.2f}'.format(v + (v * 0.2 )))
