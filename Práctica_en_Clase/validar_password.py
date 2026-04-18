def tiene_mayuscula(texto):
    for c in texto:
        if c.isupper():
            return True
    return False

def tiene_digito(texto):
    for c in texto:
        if c.isdigit():
            return True
    return False

def tiene_especial(texto):
    especiales = "!@#$%"
    for c in texto:
        if c in especiales:
            return True
    return False

def validar_password(password):
    return (
        len(password) >= 8 and
        tiene_mayuscula(password) and
        tiene_digito(password) and
        tiene_especial(password)
    )

def diagnosticar_password(password):
    if len(password) < 8:
        print("Falta longitud mínima")
    if not tiene_mayuscula(password):
        print("Falta mayúscula")
    if not tiene_digito(password):
        print("Falta dígito")
    if not tiene_especial(password):
        print("Falta carácter especial")