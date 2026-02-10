import random
import time

# Configuración masiva: 10,000 alumnos
num_alumnos = 10000
num_materias = 6

# --- INICIO DEL CRONÓMETRO ---
# Medimos la creación de los 60,000 puntos de datos
inicio_total = time.perf_counter() # Usamos perf_counter para mayor precisión en microsegundos

# Generar la matriz: 6 filas (materias) x 10,000 columnas (alumnos)
matriz_calificaciones = [[random.randint(0, 10) for _ in range(num_alumnos)] for _ in range(num_materias)]

# --- FIN DEL CRONÓMETRO ---
fin_total = time.perf_counter()
tiempo_ejecucion = fin_total - inicio_total

def imprimir_tabla(matriz, inicio, fin):
    """Imprime una sección de la matriz con formato de tabla."""
    # Validación de seguridad para no exceder los 10,000
    fin = min(fin, num_alumnos)
    inicio = max(0, inicio)
    
    # Encabezado dinámico
    header = f"{'':<12}"
    for i in range(inicio, fin):
        header += f"| Alumno {i+1:<5} "
    print(header + "|")
    print("-" * len(header))

    # Filas de Materias
    for j in range(num_materias):
        fila = f" Materia {j+1:<3} "
        for i in range(inicio, fin):
            calif = matriz[j][i]
            fila += f"| {calif:^12} "
        print(fila + "|")
        print("-" * len(header))

# --- Interfaz de Usuario ---
print("=" * 70)
print(f"SISTEMA DE BIG DATA ESCOLAR - {num_alumnos} ALUMNOS")
print("=" * 70)
print(f"📊 Total de registros generados: {num_alumnos * num_materias}")
print(f"⏱️  Tiempo de procesamiento: {tiempo_ejecucion:.6f} segundos.")
print("=" * 70)

# Vista previa de los primeros alumnos
print("\n[Vista previa: Alumnos 1 al 5]")
imprimir_tabla(matriz_calificaciones, 0, 5)

# Interacción para explorar la gran base de datos
try:
    print(f"\n¿Qué rango de alumnos deseas consultar? (1 al {num_alumnos})")
    desde = int(input("Desde el alumno nro: ")) - 1
    hasta = int(input("Hasta el alumno nro: "))
    
    if desde < 0 or hasta > num_alumnos or desde >= hasta:
        print(f"❌ Error: Rango inválido. El límite es {num_alumnos}.")
    else:
        # Si el rango es muy grande, advertimos al usuario
        if (hasta - desde) > 15:
            print("⚠️ Advertencia: Rangos mayores a 15 alumnos pueden verse desordenados en consola.")
        
        print(f"\n--- Resultados: Alumnos {desde + 1} al {hasta} ---")
        imprimir_tabla(matriz_calificaciones, desde, hasta)
except ValueError:
    print("⚠️ Error: Ingresa números enteros válidos.")