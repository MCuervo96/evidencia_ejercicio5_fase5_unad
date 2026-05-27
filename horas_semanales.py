# Nombre del estudiante: Maycol Yesid Cuervo Moreno
# Grupo: 213022B_2201
# Programa: Ingeniería Electrónica
# Problema 5 - Registro de horas trabajadas por un equipo durante la semana
# Curso: Fundamentos de Programación - Código 213022
HORAS_SEMANA = [
["Carlos Ramírez", 9, 8, 10, 9, 8],
["Laura Martínez", 7, 8, 7, 8, 7],
["Pedro Sánchez", 10, 9, 11, 10, 9],
["Sofía Torres", 8, 8, 8, 8, 8]
]
UMBRAL_HORAS = 40
def calcular_total_horas(registro):
    return sum(registro[1:])

def clasificar_jornada(total_horas):
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    return "Horario Estándar o inferior"

def generar_informe(matriz_horas):
    print("=== INFORME DE HORAS SEMANALES ===")
    for registro in matriz_horas:
        nombre = registro[0]
        total = calcular_total_horas(registro)
        clasificacion = clasificar_jornada(total)
        print(f"Recurso: {nombre}")
        print(f"Total horas: {total} h")
        print(f"Clasificación: {clasificacion}")
        print("-" * 35)

if __name__ == "__main__":
    generar_informe(HORAS_SEMANA)