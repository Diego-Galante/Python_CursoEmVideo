from datetime import date
listama = list()
listame = list()
atual = date.today().year
for c in range (0, 7):
    p = int(input('Qual ano de nascimento:'))
    if atual - p >= 18 :
        listama.append(p)
    else:
        listame.append(p)
q = len(listama)
r = len(listame)
print('Há {} pesoas maiores de idade'.format(q))
print('Há {} pessoas menores de idade'.format(r))
