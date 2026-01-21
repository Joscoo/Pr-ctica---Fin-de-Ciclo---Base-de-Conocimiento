"""
===========================================
SOLUCIONES DE PRUEBAS PROPUESTAS
GRUPO 1: CLUSTERING (K-Means)
===========================================
"""

import math

# ===========================================
# PRUEBA 1A: K-Means Simplificado
# ===========================================

print("="*60)
print("PRUEBA 1A: K-Means Simplificado (3 iteraciones)")
print("="*60)

# --- DATOS ---
puntos = [
    [2, 3],
    [3, 3],
    [2, 2],
    [8, 7],
    [7, 8],
    [8, 8]
]
centroides = [[2, 3], [8, 7]]  # Centroides iniciales

# --- FUNCIONES AUXILIARES ---
def distancia_euclidiana(p1, p2):
    """Calcula distancia euclidiana entre dos puntos"""
    suma = 0
    for i in range(len(p1)):
        suma += (p1[i] - p2[i]) ** 2
    return math.sqrt(suma)

def asignar_clusters(puntos, centroides):
    """Asigna cada punto al centroide más cercano"""
    clusters = [[] for _ in range(len(centroides))]
    
    for punto in puntos:
        # Calcular distancia a cada centroide
        distancias = []
        for centroide in centroides:
            dist = distancia_euclidiana(punto, centroide)
            distancias.append(dist)
        
        # Encontrar el centroide más cercano
        cluster_asignado = distancias.index(min(distancias))
        clusters[cluster_asignado].append(punto)
    
    return clusters

def calcular_nuevo_centroide(cluster):
    """Calcula el centroide como promedio de puntos"""
    if len(cluster) == 0:
        return None
    
    n_dimensiones = len(cluster[0])
    nuevo_centroide = []
    
    for dim in range(n_dimensiones):
        suma = sum(punto[dim] for punto in cluster)
        promedio = suma / len(cluster)
        nuevo_centroide.append(promedio)
    
    return nuevo_centroide

# --- LÓGICA PRINCIPAL ---
print(f"\nDatos: {len(puntos)} puntos")
for i, p in enumerate(puntos):
    print(f"  P{i+1}: {p}")

print(f"\nCentroides iniciales:")
print(f"  C1: {centroides[0]}")
print(f"  C2: {centroides[1]}")

# Ejecutar 3 iteraciones
for iteracion in range(3):
    print(f"\n{'='*60}")
    print(f"ITERACIÓN {iteracion + 1}")
    print(f"{'='*60}")
    
    # Paso 1: Asignar puntos a clusters
    clusters = asignar_clusters(puntos, centroides)
    
    print(f"\nAsignación de clusters:")
    for i, cluster in enumerate(clusters):
        print(f"  Cluster {i+1} ({len(cluster)} puntos): {cluster}")
    
    # Paso 2: Calcular nuevos centroides
    nuevos_centroides = []
    for i, cluster in enumerate(clusters):
        nuevo_c = calcular_nuevo_centroide(cluster)
        if nuevo_c:
            nuevos_centroides.append(nuevo_c)
            print(f"\nNuevo Centroide {i+1}: {[round(x, 2) for x in nuevo_c]}")
    
    # Actualizar centroides para siguiente iteración
    centroides = nuevos_centroides

print(f"\n{'='*60}")
print("RESULTADO FINAL")
print(f"{'='*60}")
print(f"Cluster 1: {clusters[0]}")
print(f"Centroide 1: {[round(x, 2) for x in centroides[0]]}")
print(f"\nCluster 2: {clusters[1]}")
print(f"Centroide 2: {[round(x, 2) for x in centroides[1]]}")


# ===========================================
# PRUEBA 1B: Distancia Intra-Cluster
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 1B: Distancia Intra-Cluster Promedio")
print("="*60)

# --- DATOS ---
cluster = [
    [1, 2],
    [2, 3],
    [1.5, 2.5],
    [2, 2]
]

# --- LÓGICA ---
print(f"\nCluster: {cluster}")
print(f"Número de puntos: {len(cluster)}")

distancias = []
n = len(cluster)

print("\nCalculando distancias entre todos los pares:")
for i in range(n):
    for j in range(i + 1, n):  # Solo pares únicos
        dist = distancia_euclidiana(cluster[i], cluster[j])
        distancias.append(dist)
        print(f"  d(P{i+1}, P{j+1}) = d({cluster[i]}, {cluster[j]}) = {dist:.4f}")

promedio = sum(distancias) / len(distancias)

print(f"\nTotal de distancias calculadas: {len(distancias)}")
print(f"Suma de distancias: {sum(distancias):.4f}")
print(f"Distancia intra-cluster promedio: {promedio:.2f}")


# ===========================================
# PRUEBA 1C: Normalización Z-Score
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 1C: Normalización Z-Score")
print("="*60)

# --- DATOS ---
datos = [
    [10, 20, 30],
    [15, 25, 35],
    [12, 22, 32],
    [18, 28, 38]
]

# --- FUNCIONES ---
def calcular_media_columna(datos, col):
    """Calcula la media de una columna"""
    suma = sum(fila[col] for fila in datos)
    return suma / len(datos)

def calcular_desviacion_columna(datos, col, media):
    """Calcula la desviación estándar de una columna"""
    suma_cuadrados = sum((fila[col] - media) ** 2 for fila in datos)
    varianza = suma_cuadrados / len(datos)
    return math.sqrt(varianza)

# --- LÓGICA ---
print("\nDatos originales:")
for i, fila in enumerate(datos):
    print(f"  Fila {i+1}: {fila}")

n_columnas = len(datos[0])
medias = []
desviaciones = []

print("\nEstadísticas por columna:")
for col in range(n_columnas):
    media = calcular_media_columna(datos, col)
    desv = calcular_desviacion_columna(datos, col, media)
    medias.append(media)
    desviaciones.append(desv)
    print(f"  Columna {col+1}: μ = {media:.2f}, σ = {desv:.2f}")

# Normalizar
datos_normalizados = []
for fila in datos:
    fila_normalizada = []
    for col in range(len(fila)):
        z_score = (fila[col] - medias[col]) / desviaciones[col]
        fila_normalizada.append(z_score)
    datos_normalizados.append(fila_normalizada)

print("\nDatos normalizados (Z-Score):")
for i, fila in enumerate(datos_normalizados):
    valores_redondeados = [round(x, 2) for x in fila]
    print(f"  Fila {i+1}: {valores_redondeados}")

print("\nVerificación (medias deben ser ~0):")
for col in range(n_columnas):
    media_norm = calcular_media_columna(datos_normalizados, col)
    print(f"  Columna {col+1}: μ_norm = {media_norm:.6f}")

print("\n" + "="*60)
print("FIN DE SOLUCIONES GRUPO 1")
print("="*60)
