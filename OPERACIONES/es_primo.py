def es_primo(n):
    """Retorna True si n es primo.

    Args:
        n (int): Número a evaluar.

    Returns:
        bool: True si es primo.
    """
    if n < 2:
        return False

    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False

    return True