def fatorial(a, show = False):
    """
    ->Calcula o fatorial de um número
    :param a: número a ser calculado
    :param show: (opcional) Mostrar ou não a conta
    :return: O valor do fatorial do número a
    """
    print('-' * 30)
    p = 1
    for c in range (a, 0, -1):
        p *= c
        if show:
            print(f'{c} X' if c != 1 else f'{c} =', end = ' ')
    return p
print(fatorial(5, True))
