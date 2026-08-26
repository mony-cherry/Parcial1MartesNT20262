from funciones import (
    registrar_hogares,
    validar_hogar,
    calcular_puntaje,
    clasificar_prioridad,
    registrar_entregas,
    generar_resumen
)


print("========================================")
print(" SISTEMA DE PRIORIZACIÓN DE ENTREGAS")
print("          BANCO DE ALIMENTOS")
print("========================================")


hogares = registrar_hogares()


print("\n========================================")
print("       EVALUACIÓN DE LOS HOGARES")
print("========================================")


for hogar in hogares:

    if validar_hogar(hogar):
        puntaje = calcular_puntaje(hogar)
        prioridad = clasificar_prioridad(puntaje)

        print("\nResponsable:", hogar["responsable"])
        print("Documento:", hogar["documento"])
        print("Barrio:", hogar["barrio"])
        print("Puntaje:", puntaje)
        print("Prioridad:", prioridad)

    else:
        print("\nResponsable:", hogar["responsable"])
        print("Estado: HOGAR NO VÁLIDO")


hogares = registrar_entregas(hogares)


generar_resumen(hogares)