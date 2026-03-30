sexo = ''
while sexo != 'M' and sexo != 'F' :
    sexo = str(input('Qual o seu sexo [M/F]: ')).strip().upper()[0]
print('Sexo {} registrado'.format(sexo))