"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (Código: 213022_1006)
Fase 5 - Evaluación Final POA
Estudiante: Helen Umba Chisaba
Programa: Ingeniería Multimedia
Problema 5: Cálculo de horas semanales y clasificación de jornada laboral
"""

def calcular_jornada_semanal(registro_recurso):
    """
    Calcula la suma total de horas trabajadas de lunes a viernes
    y clasifica la jornada laboral según el umbral de 40 horas.

    Parámetros:
        registro_recurso (list): Fila de la matriz con el formato
                                 [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total_horas = 0
    # Estructura repetitiva para sumar las horas de los 5 días (índices 1 al 5)
    for i in range(1, len(registro_recurso)):
        total_horas += registro_recurso[i]

    # Estructura condicional (lógica de negocio)
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def main():
    # Matriz inicial con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos Pérez", 8, 8, 9, 8, 10],
        ["Ana Gómez", 8, 8, 8, 8, 8],
        ["Luis Torres", 7, 8, 7, 8, 6],
        ["Sofía Ruiz", 9, 9, 8, 9, 8]
    ]

    print("=" * 68)
    print("   REPORTE SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    print("=" * 68)
    print(f"{'Recurso':<20} | {'Total Horas':<13} | {'Clasificación de Jornada'}")
    print("-" * 68)

    # Recorrido de la matriz por cada recurso
    for fila in matriz_horas:
        nombre_recurso = fila[0]
        total, jornada = calcular_jornada_semanal(fila)
        print(f"{nombre_recurso:<20} | {total:<13} | {jornada}")

    print("=" * 68)


if __name__ == "__main__":
    main()
