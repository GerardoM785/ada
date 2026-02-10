import random
import time

# Configuración masiva: 100,000 alumnos
num_alumnos = 100000
num_materias = 6

print("=" * 70)
print(f"🚀 INICIANDO PROCESAMIENTO DE {num_alumnos} ALUMNOS...")
print("=" * 70)

# --- INICIO DEL CRONÓMETRO ---
# Usamos perf_counter() para medir con precisión de nanosegundos
inicio_total = time.perf_counter()

# Generar la matriz: 6 filas (materias) x 100,000 columnas (alumnos)
# Usamos list comprehension que es el método más rápido en Python puro
matriz_calificaciones = [[random.randint(0, 10) for _ in range(num_alumnos)] for _ in range(num_materias)]

# --- FIN DEL CRONÓMETRO ---
fin_total = time.perf_counter()
tiempo_ejecucion = fin_total - inicio_total

def imprimir_tabla(matriz, inicio, fin):
    """Imprime una sección de la matriz con formato de tabla optimizado."""
    fin = min(fin, num_alumnos)
    inicio = max(0, inicio)
    
    # Encabezado dinámico (ajustado para números de 6 dígitos)
    header = f"{'':<12}"
    for i in range(inicio, fin):
        header += f"| Alumno {i+1:<6} "
    print(header + "|")
    print("-" * len(header))

    # Filas de Materias
    for j in range(num_materias):
        fila = f" Materia {j+1:<3} "
        for i in range(inicio, fin):
            calif = matriz[j][i]
            fila += f"| {calif:^13} "
        print(fila + "|")
        print("-" * len(header))

# --- Interfaz de Resultados ---
print(f"✅ Éxito: Se han generado {num_alumnos * num_materias:,} calificaciones.")
print(f"⏱️  Tiempo de CPU: {tiempo_ejecucion:.6f} segundos.")
print("=" * 70)

# Vista previa rápida
print("\n[Vista previa: Alumnos 1 al 3]")
imprimir_tabla(matriz_calificaciones, 0, 3)

# Buscador de registros
try:
    print(f"\n¿Qué rango deseas inspeccionar? (1 a {num_alumnos:,})")
    desde = int(input("Desde el alumno nro: ")) - 1
    hasta = int(input("Hasta el alumno nro: "))
    
    if 0 <= desde < num_alumnos and hasta <= num_alumnos:
        print(f"\n--- Resultados: Alumnos {desde + 1} al {hasta} ---")
        imprimir_tabla(matriz_calificaciones, desde, hasta)
    else:
        print("❌ Rango fuera de límites.")
except ValueError:
    print("⚠️ Error: Introduce solo números enteros.")