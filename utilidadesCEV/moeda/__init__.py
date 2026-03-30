def metade(n, cond= False):
    if cond:
        m = f'R${n/2:.2f}'
        return m.replace('.', ',')
    return n/2

def dobro(n, cond=False):
    if cond:
        m = f'R${n * 2:.2f}'
        return m.replace('.', ',')
    return n * 2

def aumentar(n, q=0, cond=False):
    if cond:
        m = f'R${n + ( n * (q / 100)):.2f}'
        return m.replace('.', ',')
    return n + ( n * (q / 100))

def diminuir(n, q=0, cond = False):
    if cond:
        m = f'R${n - (n * (q / 100)):.2f}'
        return m.replace('.', ',')
    return n - (n * (q / 100))

def moeda(num):
    m = f'R${num:.2f}'
    return m.replace('.',',')

def resumo(num, a, d):
    def formatar(num):
        m = f'R${num:.2f}'
        return m.replace('.', ',')
    def titulo(msg, num, d=''):
        if d != '':
            frase = f'{d}% {msg}:'
            return f'{frase:<20} {formatar(num)}'
        else:
            frase = f'{msg}:'
            return f'{frase:<20} {formatar(num)}'
    aumento = num + ( num * (a / 100))
    reducao = num - ( num * (d / 100))
    print('-' * 30)
    print(f'{"RESUMO DO VALOR":<30}')
    print('-' * 30)
    print(f'{titulo("Preço Analisado", num )}')
    print(f'{titulo("Dobro do preço", num * 2)}' )
    print(f'{titulo("Metade do preço", num/2)}')
    print(f'{titulo("de aumento", aumento, a)}')
    print(f'{titulo("de redução", reducao, d)}')
    print('-' * 30)