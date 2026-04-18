def maximo(lista):
    """Retorna el máximo de una lista.

    Args:
        lista (list): Lista de números.

    Returns:
        int/float: Número mayor.
    """
    mayor = lista[0]

    for num in lista:
        if num > mayor:
            mayor = num

    return mayor