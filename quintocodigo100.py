import random
import time

# Configuración
num_alumnos = 100000
num_materias = 100

print(f"--- Iniciando Escenario 1: {num_materias} materias ---")
inicio_proc = time.perf_counter()

# Creación de la matriz (Filas: Materias, Columnas: Alumnos)
matriz = [[random.randint(0, 10) for _ in range(num_alumnos)] for _ in range(num_materias)]

fin_proc = time.perf_counter()

def imprimir_tabla_segmentada(m, start_a, end_a, start_mat, end_mat):
    header = f"{'':<12}"
    for i in range(start_a, end_a):
        header += f"| Alumno {i+1:<6} "
    print(header + "|")
    print("-" * len(header))

    for j in range(start_mat, end_mat):
        fila = f" Materia {j+1:<3} "
        for i in range(start_a, end_a):
            fila += f"| {m[j][i]:^13} "
        print(fila + "|")
        print("-" * len(header))

print(f"✅ Procesamiento completado en: {fin_proc - inicio_proc:.6f} segundos.")
print("\n[Vista previa: Alumnos 1-3 | Materias 1-5]")
imprimir_tabla_segmentada(matriz, 0, 3, 0, 5)