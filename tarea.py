tareas = []
while True:
    print("\n--- Lista de tareas ---")
    print("1. agregar tarea")
    print("2. ver tareas")
    print("3. eliminar tarea")
    print("4. marcar tarea como completada")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        tarea = input("Nueva tarea: ")
        tareas.append(tarea)
        print("👌agregada")
    elif opcion == "2":
        for i, tarea in enumerate(tareas, 1):
            print(f"{i}. {tarea}")
    elif opcion == "3":
        indice = int(input("Número de tarea a eliminar: "))
        tareas.pop(indice - 1)
        print("tarea eliminada")
    elif opcion == "4":
        indice = int(input("Número de tarea a marcar como completada: "))
        tareas[indice - 1] = f"[👍] {tareas[indice - 1]}"
        print("tarea marcada como completada")
    elif opcion == "5":
        break