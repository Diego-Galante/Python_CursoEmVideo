boletim = dict()
boletim['Nome'] = str(input('Nome: '))
boletim['Média'] = float(input('Média: '))
if boletim['Média'] < 5:
    boletim['Situação'] = 'Reprovado'
    if 5 <= boletim['Média'] < 7:
        boletim['Situação'] = 'Recuperação'
else:
    boletim['Situação'] = 'Aprovado'
for k,v in boletim.items():
    print(f'{k} é igual a {v}')
