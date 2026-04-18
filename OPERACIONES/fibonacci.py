def fibonacci(n):
    """Retorna los primeros n números de Fibonacci.

    Args:
        n (int): Cantidad de números.

    Returns:
        list: Secuencia de Fibonacci.
    """
    lista = [0,1]

    for i in range(2,n):
        lista.append(lista[-1] + lista[-2])

    return lista[:n]