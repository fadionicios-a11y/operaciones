def promedio(notas):
    return sum(notas) / len(notas)

def mayor(notas):
    m = notas[0]
    for n in notas:
        if n > m:
            m = n
    return m

def menor(notas):
    m = notas[0]
    for n in notas:
        if n < m:
            m = n
    return m

def contar_aprobados(notas, minimo=61):
    cont = 0
    for n in notas:
        if n >= minimo:
            cont += 1
    return cont

def reporte(notas):
    print("\n===== REPORTE DE NOTAS =====")
    print("Notas:", notas)
    print("Promedio:", round(promedio(notas), 2))
    print("Mayor:", mayor(notas))
    print("Menor:", menor(notas))
    print("Aprobados:", contar_aprobados(notas))
    print("============================")

# 🔥 AQUÍ INTERACTÚAS
notas = []

cantidad = int(input("¿Cuántas notas vas a ingresar?: "))

for i in range(cantidad):
    nota = float(input(f"Ingrese nota {i+1}: "))
    notas.append(nota)

reporte(notas)