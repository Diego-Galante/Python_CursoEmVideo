somaidade = 0
pessoas = list()
while True:
    resp = ''
    dados = {'nome': str(input('Nome: ')), 'sexo': str(input('Sexo: [M/F] ')).upper().strip()[0]}
    while dados['sexo'] not in 'MF':
        dados['sexo'] = str(input('ERRO!Por favor,digite M ou F: ')).upper().strip()[0]
    dados['Idade'] = int(input('Idade: '))
    somaidade += dados['Idade']
    pessoas.append(dados.copy())
    dados.clear()
    while resp != 'S':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if resp == 'N':
            break
    if resp == 'N':
        break
média = somaidade/len(pessoas)
print(f'- O grupo tem {len(pessoas)} pessoas')
print(f'- A média de idade é de {média:.2f} anos')
print('- As mulheres cadastradas foram: ',end = '')
for l in pessoas:
    if l['sexo'] in 'Ff':
        print(f'{l["nome"]}', end = ' ')
print()
print('- Lista das pessoas que estão acima da média:')
for l in pessoas:
    if l['Idade'] >= média:
        for k,v in l.items():
            print(f' {k} = {v};',end = ' ')
    print()
print('<< ENCERRADO >>')


