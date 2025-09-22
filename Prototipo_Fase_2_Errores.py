lista_rutas = [
    ["Zona 10", "Próceres -> Vista Hermosa -> UVG", "Américas -> 20 Calle -> Vista Hermosa -> UVG"],
    ["Cayalá", "Austriaco -> Zona 15 -> UVG", "Rafael Landívar -> Zona 15 -> UVG"],
    ["Periférico", "Liberación -> Próceres -> Vista Hermosa -> UVG", "Hincapié -> Próceres -> Vista Hermosa -> UVG"],
    ["Carretera a El Salvador", "Próceres -> Vista Hermosa -> UVG", "Muxbal -> Zona 15 -> UVG"],
    ["Santa Catarina Pinula", "Muxbal -> Zona 15 -> UVG", "Puente alterno -> Vista Hermosa III -> UVG"]
]

print(" PROTOTIPO: RUTAS A LA UVG ")
print("1. Ver lista de orígenes")
print("2. Obtener ruta a la UVG")
print("3. Salir")

opcion = 0

while opcion != 3:
    opcion = int(input("Elige opción: "))

    if opcion == 1:
        print("---- Orígenes disponibles ----")
        for ruta_actual in lista_rutas:
            print("- " + ruta_actual[0])

    if opcion == 2:
        origen_ingresado = input("Escribe tu origen exacto: ")

        origen_encontrado = 0
        for ruta_actual in lista_rutas:
            if ruta_actual[0] == origen_ingresado:
                origen_encontrado = 1

        if origen_encontrado == 0:
            print("Error: Origen no reconocido. Utilice uno de la lista.")

        if origen_encontrado == 1:
            hora_ingresada = input("Hora (0-23): ")

            es_hora_pico = 0
            if hora_ingresada == "6" or hora_ingresada == "7" or hora_ingresada == "8" or hora_ingresada == "9":
                es_hora_pico = 1
            if hora_ingresada == "16" or hora_ingresada == "17" or hora_ingresada == "18" or hora_ingresada == "19":
                es_hora_pico = 1

            print("---- Ruta sugerida a la UVG ----")
            for ruta_actual in lista_rutas:
                if ruta_actual[0] == origen_ingresado:
                    if es_hora_pico == 1:
                        print("Hora pico (" + hora_ingresada + "h): " + ruta_actual[2])
                    else:
                        print("Hora normal (" + hora_ingresada + "h): " + ruta_actual[1])

    if opcion == 3:
        print("Saliendo del programa...")
        calificacion_correcta = 0
    while calificacion_correcta == 0:
        calificacion = int(input("Por favor califíquenos del 1 al 10: "))
        if calificacion >= 1 and calificacion <= 10:
            calificacion_correcta = 1
            print("¡Muchas gracias por utilizar nuestro prototipo!")
        else:
            print("Error: Su calificación debe estar entre 1 y 10. Intente de nuevo.")

        
    if opcion > 3:
        print("Error: Solo puede elegir entre 1 y 3. Intente de nuevo.")
