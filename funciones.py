def registrar_hogares():
    hogares = []

    print("\n========================================")
    print("        REGISTRO DE HOGARES")
    print("========================================")

    for i in range(12):
        print("\nHogar", i + 1)

        documento = input("Documento del responsable: ")
        responsable = input("Nombre completo: ")
        barrio = input("Barrio de residencia: ")
        integrantes = int(input("Cantidad de integrantes: "))
        menores = int(input("Cantidad de menores: "))
        adultos_mayores = int(input("Cantidad de adultos mayores: "))
        ingreso_mensual = float(input("Ingreso mensual estimado: "))

        hogar = {
            "documento": documento,
            "responsable": responsable,
            "barrio": barrio,
            "integrantes": integrantes,
            "menores": menores,
            "adultos_mayores": adultos_mayores,
            "ingreso_mensual": ingreso_mensual,
            "entregado": False
        }

        hogares.append(hogar)

    return hogares


def validar_hogar(hogar):
    if hogar["integrantes"] <= 0:
        return False

    if hogar["menores"] < 0:
        return False

    if hogar["adultos_mayores"] < 0:
        return False

    if hogar["menores"] + hogar["adultos_mayores"] > hogar["integrantes"]:
        return False

    if hogar["ingreso_mensual"] < 0:
        return False

    return True


def calcular_puntaje(hogar):
    puntaje = 0

    if hogar["ingreso_mensual"] < 1000000:
        puntaje += 2
    elif hogar["ingreso_mensual"] <= 2000000:
        puntaje += 1

    if hogar["menores"] >= 3:
        puntaje += 3
    else:
        puntaje += hogar["menores"]

    if hogar["adultos_mayores"] > 0:
        puntaje += 2

    if hogar["integrantes"] >= 5:
        puntaje += 1

    return puntaje


def clasificar_prioridad(puntaje):
    if puntaje <= 2:
        return "Baja"
    elif puntaje <= 4:
        return "Media"
    elif puntaje <= 6:
        return "Alta"
    else:
        return "Urgente"


def registrar_entregas(hogares):
    print("\n========================================")
    print("         REGISTRO DE ENTREGAS")
    print("========================================")

    for hogar in hogares:

        if validar_hogar(hogar):
            print("\nResponsable:", hogar["responsable"])
            print("Documento:", hogar["documento"])
            print("Barrio:", hogar["barrio"])

            puntaje = calcular_puntaje(hogar)
            prioridad = clasificar_prioridad(puntaje)

            print("Puntaje:", puntaje)
            print("Prioridad:", prioridad)

            respuesta = input("¿Se entregó el paquete? (s/n): ")

            if respuesta.lower() == "s":
                hogar["entregado"] = True
            else:
                hogar["entregado"] = False

        else:
            print(
                "\nEl hogar de",
                hogar["responsable"],
                "no es válido y no puede recibir el paquete."
            )

    return hogares


def generar_resumen(hogares):
    total_validos = 0
    baja = 0
    media = 0
    alta = 0
    urgente = 0
    entregados = 0
    pendientes = 0

    for hogar in hogares:

        if validar_hogar(hogar):
            total_validos += 1

            puntaje = calcular_puntaje(hogar)
            prioridad = clasificar_prioridad(puntaje)

            if prioridad == "Baja":
                baja += 1
            elif prioridad == "Media":
                media += 1
            elif prioridad == "Alta":
                alta += 1
            elif prioridad == "Urgente":
                urgente += 1

            if hogar["entregado"]:
                entregados += 1
            else:
                pendientes += 1

    print("\n========================================")
    print("            RESUMEN FINAL")
    print("========================================")

    print("Hogares válidos:", total_validos)

    print("\nPrioridades:")
    print("Baja:", baja)
    print("Media:", media)
    print("Alta:", alta)
    print("Urgente:", urgente)

    print("\nEntregas:")
    print("Paquetes entregados:", entregados)
    print("Paquetes pendientes:", pendientes)

    print("========================================")