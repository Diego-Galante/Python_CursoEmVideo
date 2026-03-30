mediat = 0
homens = list()
mumenor = list()
for c in range(1, 5):
    n = str(input('Qual o seu nome:'))
    i = int(input('Qual sua idade:'))
    s = str(input('Homem ou Mulher:'))
    mediat = mediat + i
    if s.lower() == 'homem' :
        homens += [(n , i)]
    if s.lower() == 'mulher' and i < 20:
        mumenor += [n]
homens.sort(key=lambda item: (item [1]), reverse=True)
media = mediat/4
print('A média de idade das pessoas registradas foram {}'.format(media))
print('O homem mais velho dos registrados foi o {} com {} anos'.format(homens[0][0], homens[0][1]))
print('Das pessoas registradas,{} são mulheres com menos de 20 anos'.format(len(mumenor)))
