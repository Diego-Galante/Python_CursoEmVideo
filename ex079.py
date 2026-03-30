n = 0
tabela = list()
while True:
    n += 1
    num = int(input('Digite um valor:'))
    if n == 1:
        tabela.append(num)
        print('Valor adicionado com sucesso...')
    else:
        if num in tabela:
            print('Valor duplicado!Não vou adicionar...')
        else:
            print('Valor adicionado com sucesso...')
            tabela.append(num)
    cond = str(input('Quer continuar? [S/N]')).strip().upper()[0]
    if cond in 'N':
        break
tabela.sort()
print(f'Você digitou os valores {tabela}')
