completo = list()
while True:
    resp = ''
    soma = 0
    tabela = {'nome': str(input('Nome do jogador: ')), 'gols': list()}
    quant = int(input(f'Quantas partidas {tabela['nome']} jogou? '))
    for c in range (0,quant):
        gol = int(input(f'Quantos gols na partida {c + 1}: '))
        tabela['gols'].append(gol)
        soma += gol
    tabela['total'] = soma
    completo.append(tabela.copy())
    del tabela
    while resp != 'S':
        resp = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
        if resp in 'N':
            break
    if resp  in 'N':
        break
    print('-' * 50)
print(f'{"Cod":<5} {"Nome":<15} {"Gols":<10} {"Total":^30}')
print('-' * 50)
for pos,l in enumerate(completo):
    print('{:<5} {:<15} {:<10} {:^30}'.format(pos, l['nome'], str(l['gols']), l['total']))
print('-' * 50)
while True:
    position = int(input('Mostrar dados de qual jogador? (999 para parar)  '))
    if position == 999:
        break
    if position > len(completo) - 1:
        position = int(input('Esse jogador não existe.Mostrar dados de qual jogador? (999 para parar)  '))
    print(f'-- LEVAMENTO DO JOGADOR {completo[position]["nome"]}')
    for pos,c in enumerate(completo[position]['gols']):
        print(f'No jogo {pos + 1} fez {c}')
    print('-' * 50)

