def calcular_billetes(monto):
    if monto % 20 != 0:
        print("Error: el monto debe ser múltiplo de 20")
        return None

    b200 = monto // 200
    monto %= 200

    b100 = monto // 100
    monto %= 100

    b50 = monto // 50
    monto %= 50

    b20 = monto // 20

    print(f"{b200}x Q200, {b100}x Q100, {b50}x Q50, {b20}x Q20")