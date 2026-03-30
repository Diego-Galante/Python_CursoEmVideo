def ajuda(a):
    print('\033[30:42m~' * (4 + len('SISTEMA DE AJUDA')))
    print(f'{'SISTEMA DE AJUDA':^15}')
    print('~' * (4 + len('SISTEMA DE AJUDA')))
    print('\033[m',end = '')
    global pesquisa
    pesquisa = str(input(a))
    print('\033[30:46m~' * (4 +len('Acessando o manual de comando') + len(pesquisa)))
    print(f"{'Acessando o manual de comando'} '{pesquisa}' ")
    print('~' * (4 + len('Acessando o manual de comando') + len(pesquisa)))
    print('\033[m', end='')
    print('\033[30:45m')
    print(f'{help(pesquisa)}\033[m')
pesquisa = str()
while True:
    cond = ajuda('Função ou Biblioteca >')
    if pesquisa == 'fim':
        break
