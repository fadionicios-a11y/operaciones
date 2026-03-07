# Tablas de multiplicar
for numero in range(1, 11):  # tablas del 1 al 10
    print(f"\n--- Tabla del {numero} ---")

    for i in range(1, 13):  # multiplicar del 1 al 12
        resultado = numero * i
        print(f"{numero} x {i:2d} = {resultado:3d}")

   # --- Tabla del 2 ---
# 2 x  1 =   2
# 2 x  2 =   4
# 2 x  3 =   6
# ...
# 2 x 12 =  24
