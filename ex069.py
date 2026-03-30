maior18 = 0
homens = 0
mulher20 = 0
while True :
    print('-' * 20)
    print('CADASTRE UMA PESSOA')
    print('-' * 20)
    idade = int(input('Idade: '))
    sexo = str()
    while True:
        sexo = str(input('Sexo [M/F]: ')).upper().strip()[0]
        if sexo in 'MF' :
            break
    print('-' * 20)
    if idade >= 18 :
        maior18 += 1
    if sexo == 'M' :
        homens += 1
    if sexo == 'F' and idade < 20 :
        mulher20 += 1
    cond = str()
    while True:
        cond = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
        if cond in 'SN':
            break
    if cond == 'N' :
        break
print('=' * 5, 'FIM DO PROGRAMA', '=' * 5)
print(f'Total de pessoas com mais de 18 ano: {maior18}')
print(f'Ao todo temos {homens} homens cadastrados')
print(f'E temos {mulher20} mulheres com menos de 20 anos')
