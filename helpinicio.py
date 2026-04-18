from datetime import datetime

reportes = []
notificaciones = []

while True:
    print("\n--- 🏘️ Sistema Comunitario ---")

    nombre = input("Nombre o número de casa: ")
    categoria = input("Tipo (Seguridad/Mantenimiento/Mascotas/Quejas/Ruta de camión): ")
    detalle = input("Descripción: ")

    if nombre.strip() != "" and detalle.strip() != "":
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

        # Si es ruta de camión → notificación especial
        if categoria.lower() == "ruta de camión":
            noti = {
                "Fecha": fecha,
                "Vecino": nombre,
                "Mensaje": detalle
            }
            notificaciones.insert(0, noti)

            print("\n🚨🚍 NOTIFICACIÓN IMPORTANTE 🚍🚨")
            print(f"📅 {fecha}")
            print(f"👤 Vecino: {nombre}")
            print(f"📢 Ruta de camión reportada: {detalle}")
            print("🔔 Esta información ha sido notificada a la comunidad\n")

        else:
            reporte = {
                "Fecha": fecha,
                "Vecino": nombre,
                "Tipo": categoria,
                "Descripción": detalle
            }
            reportes.insert(0, reporte)

            print(f"\n✅ Gracias por tu reporte, vecino {nombre}")

    else:
        print("\n⚠️ Debes llenar todos los campos")
        continue

    # Mostrar notificaciones primero
    if len(notificaciones) > 0:
        print("\n🚨 NOTIFICACIONES ACTIVAS:")
        for n in notificaciones:
            print(f"🚍 {n['Fecha']} - {n['Mensaje']} (por {n['Vecino']})")

    # Mostrar reportes normales
    if len(reportes) > 0:
        print("\n📋 Reportes actuales:")
        for r in reportes:
            print(f"{r['Fecha']} | {r['Tipo']} | {r['Descripción']} (por {r['Vecino']})")

    # Preguntar si continuar
    opcion = input("\n¿Deseas enviar otro reporte? (si/no): ").lower()

    if opcion != "si":
        print("\n👋 Sistema finalizado. ¡Hasta luego!")
        break