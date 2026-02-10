import random
import time

num_alumnos = 100000
num_materias = 10000

print(f"--- ⚠️ Iniciando Escenario Masivo: {num_materias} materias ---")
print("Generando 1,000,000,000 de calificaciones...")

inicio_proc = time.perf_counter()

# Generación masiva (Uso intensivo de RAM)
matriz = [[random.randint(0, 10) for _ in range(num_alumnos)] for _ in range(num_materias)]

fin_proc = time.perf_counter()

def imprimir_tabla_segmentada(m, start_a, end_a, start_mat, end_mat):
    # Ajustamos el ancho para que quepan números de materias de hasta 5 dígitos
    header = f"{'':<15}"
    for i in range(start_a, end_a):
        header += f"| Alumno {i+1:<6} "
    print(header + "|")
    print("-" * len(header))

    for j in range(start_mat, end_mat):
        fila = f" Materia {j+1:<6} "
        for i in range(start_a, end_a):
            fila += f"| {m[j][i]:^13} "
        print(fila + "|")
        print("-" * len(header))

print(f"✅ Procesamiento masivo completado en: {fin_proc - inicio_proc:.6f} segundos.")
print("\n[Vista previa: Alumnos 1-3 | Materias 9995-10000]")
# Mostramos las últimas materias para probar la escala
imprimir_tabla_segmentada(matriz, 0, 3, 9995, 10000)