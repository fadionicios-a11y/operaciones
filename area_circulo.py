import math

def area_circulo(radio):
    """
    Calcula el área de un círculo.

    Args: radio (float): Radio del círculo.

    Returns:
        float: Área del círculo.
    """
    return math.pi * radio ** 2


def es_primo(n):
    """
    Determina si un número es primo.
    Args:  n (int): Número a evaluar.

    Returns: bool: True si es primo, False si no.
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def factorial(n):
    """
    Calcula el factorial de un número.

    Args: 
    n (int): Número entero.

    Returns: int: Factorial de n.
    """
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado


def fibonacci(n):
    """
    Retorna los primeros n números de Fibonacci.

    Args: n (int): Cantidad de números.

    Returns:  list: Lista con la secuencia Fibonacci.
    """
    secuencia = [0, 1]
    for i in range(2, n):
        secuencia.append(secuencia[-1] + secuencia[-2])
    return secuencia[:n]


def celsius_a_fahrenheit(c):
    """
    Convierte Celsius a Fahrenheit.

    Args: c (float): Temperatura en Celsius.

    Returns: float: Temperatura en Fahrenheit.
    """
    return (c * 9/5) + 32


def maximo(lista):
    """
    Encuentra el número máximo de una lista sin usar max().

    Args: lista (list): Lista de números.

    Returns: int/float: Número mayor de la lista.
    """
    mayor = lista[0]
    for num in lista:
        if num > mayor:
            mayor = num
    return mayor
