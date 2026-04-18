def celsius_a_fahrenheit(c):
    return c * 9/5 + 32

def fahrenheit_a_celsius(f):
    return (f - 32) * 5/9

def celsius_a_kelvin(c):
    return c + 273.15

def convertir(valor, origen, destino):
    if origen == destino:
        return valor

    if origen == 'F':
        valor = fahrenheit_a_celsius(valor)
    elif origen == 'K':
        valor = valor - 273.15

    if destino == 'C':
        return valor
    elif destino == 'F':
        return celsius_a_fahrenheit(valor)
    elif destino == 'K':
        return celsius_a_kelvin(valor)
    else:
        return None