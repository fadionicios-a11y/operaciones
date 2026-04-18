def factorial(n):
    """Calcula el factorial de n.

    Args:
        n (int): Número.

    Returns:
        int: Factorial de n.
    """
    resultado = 1
    for i in range(1, n+1):
        resultado *= i
    return resultado