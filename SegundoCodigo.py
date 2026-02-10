import random
import time

# Configuración actualizada para 1,000 alumnos
num_alumnos = 1000
num_materias = 6

# --- INICIO DEL CRONÓMETRO ---
# Medimos cuánto tarda en crearse la matriz de 6,000 elementos
inicio_total = time.time()

# Generar la matriz: 6 filas (materias) x 1000 columnas (alumnos)
matriz_calificaciones = [[random.randint(0, 10) for _ in range(num_alumnos)] for _ in range(num_materias)]

# --- FIN DEL CRONÓMETRO ---
fin_total = time.time()
tiempo_ejecucion = fin_total - inicio_total

def imprimir_tabla(matriz, inicio, fin):
    """Imprime una sección de la matriz con formato de tabla."""
    # Aseguramos que no intente mostrar más del límite de 1,000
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
print("=" * 60)
print(f"SISTEMA DE GESTIÓN ESCOLAR - SEDE {num_alumnos} ALUMNOS")
print("=" * 60)
print(f"✅ Matriz generada con {num_alumnos * num_materias} calificaciones individuales.")
print(f"⏱️ Tiempo exacto de procesamiento: {tiempo_ejecucion:.6f} segundos.")
print("=" * 60)

# Vista previa inicial (Primeros 5 alumnos)
print("\nVista previa (Alumnos 1 al 5):")
imprimir_tabla(matriz_calificaciones, 0, 5)

# Interacción para buscar en el gran volumen de datos
try:
    print(f"\n¿Qué rango de alumnos deseas consultar? (1 al {num_alumnos})")
    desde = int(input("Desde el alumno nro: ")) - 1
    hasta = int(input("Hasta el alumno nro: "))
    
    if desde < 0 or hasta > num_alumnos or desde >= hasta:
        print(f"Error: Por favor ingresa un rango válido entre 1 y {num_alumnos}.")
    else:
        print(f"\n--- Mostrando Tabla: Alumnos {desde + 1} al {hasta} ---")
        imprimir_tabla(matriz_calificaciones, desde, hasta)
except ValueError:
    print("⚠️ Entrada no válida. Se esperaba un número entero.")