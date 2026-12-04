import numpy as np

# ============================================================
# PAGERANK: IMPORTANCIA DE PÁGINAS VÍA MULTIPLICACIÓN MATRICIAL
# ============================================================

# Enlaces entre 5 páginas:
# A -> B, C
# B -> D
# C -> D
# D -> C, E
# E -> A

# Matriz de transición M:
# M[i][j] = probabilidad de ir de la página j a la página i
# Cada COLUMNA suma a 1
M = np.array([
    [0,   0,   0,   0,   1  ],   # fila A
    [0.5, 0,   0,   0,   0  ],   # fila B
    [0.5, 0,   0,   0.5, 0  ],   # fila C
    [0,   1,   1,   0,   0  ],   # fila D
    [0,   0,   0,   0.5, 0  ]    # fila E
])

# Verificación: cada columna debe sumar 1
print("Suma de columnas (debe ser todas 1):")
print(M.sum(axis=0))

# Parámetros
d = 0.85       # factor de amortiguación (teleportación de Google)
n = 5          # número de páginas

# Vector inicial: todas las páginas con igual importancia
r = np.ones(n) / n

# Iterar hasta converger
print("\nIteración | PageRank A | PageRank B | PageRank C | PageRank D | PageRank E")
print("-" * 80)

for i in range(100):
    r_new = d * (M @ r) + (1 - d) / n   # ← MULTIPLICACIÓN MATRICIAL
    if np.abs(r_new - r).sum() < 1e-10:
        print(f"Convergió en la iteración {i}")
        break
    r = r_new
    if i < 5 or i % 20 == 0:
        print(f"  {i:4d}     |   {r[0]:.4f}   |   {r[1]:.4f}   |   {r[2]:.4f}   |   {r[3]:.4f}   |   {r[4]:.4f}")

# Resultado final
pages = ["A", "B", "C", "D", "E"]
print("\n--- PageRank Final ---")
ranking = sorted(zip(pages, r), key=lambda x: x[1], reverse=True)
for i, (page, score) in enumerate(ranking, 1):
    print(f"  {i}. Página {page}: {score:.4f}")