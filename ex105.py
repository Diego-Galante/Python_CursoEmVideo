def notas(*num,sit=False):
    """

    :param num:valores das notas(aceita várias)
    :param sit:(opcional) Mostra ou não a situação
    :return:dicionário com várias informações sobre as notas
    """
    print('-' * 30)
    ficha = dict()
    ficha['total'] = len(num)
    ficha['maior'] = max(num)
    ficha['menor'] = min(num)
    ficha['média'] = round(sum(num)/len(num), 2)
    if sit:
        if 5 <= ficha['média'] <= 7:
            ficha['situação'] = 'Razoável'
        if ficha['média'] > 7:
            ficha['situação'] = 'Boa'
        else:
            ficha['situação'] = 'Ruim'
    return ficha
print(notas(2, 6, 1, 0, 5, 9,sit=True))
