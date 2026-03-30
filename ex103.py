def ficha(a, b):
    if a.strip() == '':
        a = '<Desconhecido>'
    if b.isnumeric():
        b = int(b)
    else:
        b = 0
    print(f'O jogador {a} fez {b} gol(s) no campeonato')
nome = str(input('Nome do jogador:'))
gol = str(input('Número de gols:'))
ficha(nome, gol)
