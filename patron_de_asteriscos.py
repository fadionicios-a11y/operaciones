# Triangulo de asteriscos
n = 5
for i in range(1, n + 1):
    print("*" * i)

    #triangulo invertido
    for i in range(n, 0, -1):
        print("*" * i)

        # piramide centrada
        for i in range(1, n + 1):
            espacios = " " * (n - i)
            asteriscos = "*" * (2 * i - 1)
            print(espacios + asteriscos)
            
# Parte superior (piramide)
for i in range(1, n + 1):
    espacios = " " * (n - i)
    asteriscos = "*" * (2 * i - 1)
    print(espacios + asteriscos)

# Parte inferior (invertida)
for i in range(n - 1, 0, -1):
    espacios = " " * (n - i)
    asteriscos = "*" * (2 * i - 1)
    print(espacios + asteriscos)