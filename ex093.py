soma = 0
tabela = {'nome': str(input('Nome do jogador: ')), 'gols': list()}
quant = int(input(f'Quantas partidas {tabela['nome']} jogou? '))
for c in range (0,quant):
    gol = int(input(f'Quantos gols na partida {c + 1}: '))
    tabela['gols'].append(gol)
    soma += gol
tabela['total'] = soma
print('=-' * 30)
print(tabela)
print('=-' * 30)
for k, v in tabela.items():
    print(f'O campo {k} tem valor {v}')
print('=-' * 30)
print(f'O jogador {tabela["nome"]} jogou {quant} partidas')
for pos,c in enumerate(tabela['gols']):
    print(f'    => Na partida {pos + 1},fez {c} gols')
print(f'Foi um total de {tabela["total"] } gols')
