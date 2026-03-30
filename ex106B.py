from time import sleep
c = ('\033[m', #0 - sem cores
     '\033[0;30;41m', #1 - vermelho
    '\033[0;30;42m', #2 - verde
     '\033[0;30;43m', #3 - amarelo
     '\033[0;30;44m', #4 - azul
     '\033[0;30;45m', #5 - roxo
     '\033[7;30;47m' #6 - Branco
     )
def ajuda(com):
    titulo(f'Acessando o manual do comando\'{com}\'',4)
    print(c[6],end = '')
    help(com)
    print(c[0],end = '')


def titulo(msg, cor=0):
    tam = len(msg)
    print(c[cor], end = '')
    print('~' * (tam + 4))
    print(msg)
    print('~' * (tam + 4))
    print(c[0], end = '')
    sleep(1)

#PROGRAMA PRINCIPAL
comando = ''
while True:
    titulo('SISTEMA DE AJUDA',2)
    comando = str(input('Função ou Biblioteca > '))
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
titulo('ATÉ LOGO', 1)
