#Fundamentos de Programación (213022) - UNAD
#Fase 5 - Evaluación Final POA
#Problema 5: Horas trabajadas por un equipo durante la semana

#Formato de cada fila de la matriz:
#[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]


# Datos iniciales: matriz con 4 recursos y las horas de cada día
matriz_horas = [
    ["Ana",    8, 9, 8, 10, 9],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura",  7, 8, 6, 8, 7],
    ["Jorge",  10, 10, 9, 9, 8],
]


def sumar_horas(fila):
    total = 0
    for i in range(1, len(fila)):
        total = total + fila[i]
    return total


def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_informe(matriz):
    print("---------------------------------------------")
    print("INFORME DE HORAS SEMANALES")
    print("---------------------------------------------")

    for fila in matriz:
        nombre = fila[0]
        total = sumar_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(nombre, "- Total:", total, "horas -", clasificacion)

    print("---------------------------------------------")


mostrar_informe(matriz_horas)