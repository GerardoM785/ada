import random
import time

# Configuración inicial
num_alumnos = 500
num_materias = 6

# --- INICIO DEL CRONÓMETRO ---
inicio_total = time.time()

# 1. Generar la matriz: 6 filas (materias) x 500 columnas (alumnos)
matriz_calificaciones = [[random.randint(0, 10) for _ in range(num_alumnos)] for _ in range(num_materias)]

# --- FIN DEL CRONÓMETRO DE GENERACIÓN ---
fin_total = time.time()
tiempo_ejecucion = fin_total - inicio_total

def imprimir_tabla(matriz, inicio, fin):
    """Imprime una sección de la matriz con formato de tabla."""
    fin = min(fin, num_alumnos)
    header = f"{'':<12}"
    for i in range(inicio, fin):
        header += f"| Alumno {i+1:<4} "
    print(header + "|")
    print("-" * len(header))

    for j in range(num_materias):
        fila = f" Materia {j+1:<3} "
        for i in range(inicio, fin):
            calif = matriz[j][i]
            fila += f"| {calif:^10} "
        print(fila + "|")
        print("-" * len(header))

# --- Interfaz de Usuario ---
print("=" * 50)
print("SISTEMA DE GESTIÓN ESCOLAR")
print("=" * 50)
print(f"✅ Se han generado {num_alumnos * num_materias} calificaciones.")
print(f"⏱️ Tiempo de ejecución del procesamiento: {tiempo_ejecucion:.6f} segundos.")
print("=" * 50)

# Vista previa inicial
print("\nVista previa (Alumnos 1 al 5):")
imprimir_tabla(matriz_calificaciones, 0, 5)

# Interacción
try:
    print("\n¿Deseas ver otro rango de alumnos?")
    desde = int(input("Desde el alumno nro: ")) - 1
    hasta = int(input("Hasta el alumno nro: "))
    
    if desde < 0 or hasta > num_alumnos:
        print("Error: El rango debe estar entre 1 y 500.")
    else:
        print(f"\nResultados del {desde + 1} al {hasta}:")
        imprimir_tabla(matriz_calificaciones, desde, hasta)
except ValueError:
    print("Entrada no válida. Se esperaba un número entero.")