print('-' * 30)
nasc = int(input('Em que ano você nasceu:'))
def voto(a):
    from datetime import date
    ano = date.today().year
    idade = ano - a
    print(f'Com {idade} anos: ', end = '')
    if 18 <= idade < 65:
        return 'VOTO OBRIGATÓRIO'
    if 16 <= idade < 18 or idade >= 65:
        return 'VOTO OPCIONAL'
    else:
        return 'VOTO NEGADO'

print(voto(nasc))

