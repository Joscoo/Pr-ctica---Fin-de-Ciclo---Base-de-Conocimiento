"""
===========================================
IMPLEMENTACIÓN DE K-MEANS DESDE CERO
===========================================
Este código implementa el algoritmo K-Means sin usar
librerías externas complejas, solo Python puro.

¿QUÉ ES K-MEANS?
K-Means es un algoritmo de aprendizaje no supervisado que
agrupa datos en K clusters (grupos) basándose en similitud.
"""

import random
import math


# ===========================================
# FUNCIONES AUXILIARES
# ===========================================

def distancia_euclidiana(punto1, punto2):
    """
    Calcula la distancia euclidiana entre dos puntos.
    
    Ejemplo:
    punto1 = [1, 2]
    punto2 = [4, 6]
    distancia = sqrt((4-1)^2 + (6-2)^2) = sqrt(9 + 16) = 5
    """
    suma = 0
    for i in range(len(punto1)):
        suma += (punto1[i] - punto2[i]) ** 2
    return math.sqrt(suma)


def generar_datos_ejemplo(n_puntos=100, n_dimensiones=2):
    """
    Genera datos de ejemplo aleatorios.
    """
    datos = []
    for _ in range(n_puntos):
        punto = [random.uniform(0, 100) for _ in range(n_dimensiones)]
        datos.append(punto)
    return datos


def imprimir_punto(punto, decimales=2):
    """
    Imprime un punto con formato bonito.
    """
    valores = [round(val, decimales) for val in punto]
    return str(valores)


# ===========================================
# CLASE K-MEANS
# ===========================================

class KMeans:
    """
    Implementación del algoritmo K-Means.
    
    Parámetros:
    - k: número de clusters
    - max_iteraciones: máximo de iteraciones
    - tolerancia: criterio de convergencia
    """
    
    def __init__(self, k=3, max_iteraciones=100, tolerancia=0.0001):
        self.k = k
        self.max_iteraciones = max_iteraciones
        self.tolerancia = tolerancia
        self.centroides = []
        self.clusters = []
    
    def inicializar_centroides(self, datos):
        """
        Inicializa los centroides seleccionando k puntos aleatorios.
        """
        # Crear una copia de los índices
        indices = list(range(len(datos)))
        # Mezclar aleatoriamente
        random.shuffle(indices)
        # Seleccionar los primeros k puntos
        self.centroides = [datos[indices[i]].copy() for i in range(self.k)]
        
        print(f"\nCentroides iniciales:")
        for i, centroide in enumerate(self.centroides):
            print(f"  Centroide {i}: {imprimir_punto(centroide)}")
    
    def asignar_clusters(self, datos):
        """
        Asigna cada punto al cluster del centroide más cercano.
        """
        # Crear k listas vacías para los clusters
        self.clusters = [[] for _ in range(self.k)]
        
        # Para cada punto
        for punto in datos:
            # Encontrar el centroide más cercano
            distancias = [distancia_euclidiana(punto, centroide) 
                         for centroide in self.centroides]
            cluster_mas_cercano = distancias.index(min(distancias))
            
            # Asignar el punto a ese cluster
            self.clusters[cluster_mas_cercano].append(punto)
    
    def actualizar_centroides(self):
        """
        Actualiza los centroides como el promedio de los puntos en cada cluster.
        """
        nuevos_centroides = []
        
        for cluster in self.clusters:
            if len(cluster) == 0:
                # Si el cluster está vacío, mantener el centroide anterior
                nuevos_centroides.append(self.centroides[len(nuevos_centroides)])
            else:
                # Calcular el promedio de cada dimensión
                n_dimensiones = len(cluster[0])
                nuevo_centroide = []
                
                for dim in range(n_dimensiones):
                    # Sumar todos los valores de esta dimensión
                    suma = sum(punto[dim] for punto in cluster)
                    # Calcular promedio
                    promedio = suma / len(cluster)
                    nuevo_centroide.append(promedio)
                
                nuevos_centroides.append(nuevo_centroide)
        
        return nuevos_centroides
    
    def ha_convergido(self, nuevos_centroides):
        """
        Verifica si los centroides han convergido (cambio < tolerancia).
        """
        for i in range(self.k):
            distancia = distancia_euclidiana(self.centroides[i], 
                                            nuevos_centroides[i])
            if distancia > self.tolerancia:
                return False
        return True
    
    def entrenar(self, datos):
        """
        Ejecuta el algoritmo K-Means.
        
        PASOS DEL ALGORITMO:
        1. Inicializar centroides aleatoriamente
        2. Repetir hasta convergencia:
           a. Asignar cada punto al centroide más cercano
           b. Actualizar centroides como promedio de sus puntos
        """
        print("\n" + "="*50)
        print(f"EJECUTANDO K-MEANS CON K={self.k}")
        print("="*50)
        
        # Paso 1: Inicializar centroides
        self.inicializar_centroides(datos)
        
        # Paso 2: Iterar
        for iteracion in range(self.max_iteraciones):
            print(f"\n--- Iteración {iteracion + 1} ---")
            
            # Asignar puntos a clusters
            self.asignar_clusters(datos)
            
            # Mostrar tamaño de clusters
            print("Tamaño de clusters:")
            for i, cluster in enumerate(self.clusters):
                print(f"  Cluster {i}: {len(cluster)} puntos")
            
            # Actualizar centroides
            nuevos_centroides = self.actualizar_centroides()
            
            # Verificar convergencia
            if self.ha_convergido(nuevos_centroides):
                print(f"\n¡Convergencia alcanzada en iteración {iteracion + 1}!")
                break
            
            # Actualizar centroides
            self.centroides = nuevos_centroides
        
        print("\n" + "="*50)
        print("ENTRENAMIENTO COMPLETADO")
        print("="*50)
        
        # Mostrar centroides finales
        print("\nCentroides finales:")
        for i, centroide in enumerate(self.centroides):
            print(f"  Centroide {i}: {imprimir_punto(centroide)}")
    
    def predecir(self, punto):
        """
        Predice a qué cluster pertenece un nuevo punto.
        """
        distancias = [distancia_euclidiana(punto, centroide) 
                     for centroide in self.centroides]
        return distancias.index(min(distancias))
    
    def obtener_clusters(self):
        """
        Retorna los clusters asignados.
        """
        return self.clusters
    
    def obtener_centroides(self):
        """
        Retorna los centroides.
        """
        return self.centroides


# ===========================================
# EJEMPLO DE USO
# ===========================================

def ejemplo_simple():
    """
    Ejemplo simple con datos pequeños para ver cómo funciona.
    """
    print("\n" + "="*50)
    print("EJEMPLO 1: DATOS SIMPLES 2D")
    print("="*50)
    
    # Crear datos de ejemplo (puntos en 2D)
    datos = [
        [1, 1],
        [1.5, 2],
        [3, 4],
        [5, 7],
        [3.5, 5],
        [4.5, 5],
        [3.5, 4.5],
        [8, 8],
        [8.5, 9],
        [9, 10]
    ]
    
    print(f"\nDatos ({len(datos)} puntos):")
    for i, punto in enumerate(datos):
        print(f"  Punto {i}: {punto}")
    
    # Crear modelo K-Means con k=3
    kmeans = KMeans(k=3, max_iteraciones=50)
    
    # Entrenar el modelo
    kmeans.entrenar(datos)
    
    # Mostrar resultados
    print("\nClusters finales:")
    clusters = kmeans.obtener_clusters()
    for i, cluster in enumerate(clusters):
        print(f"\nCluster {i}:")
        for punto in cluster:
            print(f"  {imprimir_punto(punto)}")
    
    # Predecir un nuevo punto
    nuevo_punto = [2, 3]
    cluster_predicho = kmeans.predecir(nuevo_punto)
    print(f"\nNuevo punto {nuevo_punto} pertenece al cluster: {cluster_predicho}")


def ejemplo_aleatorio():
    """
    Ejemplo con datos aleatorios más grandes.
    """
    print("\n\n" + "="*50)
    print("EJEMPLO 2: DATOS ALEATORIOS")
    print("="*50)
    
    # Generar 50 puntos aleatorios en 2D
    random.seed(42)  # Para reproducibilidad
    datos = generar_datos_ejemplo(n_puntos=50, n_dimensiones=2)
    
    print(f"\nGenerados {len(datos)} puntos aleatorios")
    print("Primeros 5 puntos:")
    for i in range(5):
        print(f"  Punto {i}: {imprimir_punto(datos[i])}")
    
    # Crear y entrenar modelo
    kmeans = KMeans(k=4, max_iteraciones=100)
    kmeans.entrenar(datos)
    
    # Mostrar estadísticas
    print("\nEstadísticas de clusters:")
    clusters = kmeans.obtener_clusters()
    centroides = kmeans.obtener_centroides()
    
    for i in range(len(clusters)):
        print(f"\nCluster {i}:")
        print(f"  Centroide: {imprimir_punto(centroides[i])}")
        print(f"  Número de puntos: {len(clusters[i])}")
        if len(clusters[i]) > 0:
            print(f"  Primeros 3 puntos:")
            for j in range(min(3, len(clusters[i]))):
                print(f"    {imprimir_punto(clusters[i][j])}")


# ===========================================
# EXPLICACIÓN DEL ALGORITMO
# ===========================================

def explicar_algoritmo():
    """
    Imprime una explicación del algoritmo K-Means.
    """
    print("\n" + "="*50)
    print("¿CÓMO FUNCIONA K-MEANS?")
    print("="*50)
    print("""
K-Means es un algoritmo de clustering (agrupamiento) que:

1. OBJETIVO:
   Dividir N puntos de datos en K grupos (clusters) donde cada
   punto pertenece al cluster con el centroide más cercano.

2. PASOS DEL ALGORITMO:
   
   a) Inicialización:
      - Elegir K puntos aleatorios como centroides iniciales
   
   b) Asignación:
      - Para cada punto, calcular la distancia a cada centroide
      - Asignar el punto al cluster del centroide más cercano
   
   c) Actualización:
      - Recalcular cada centroide como el promedio (centro)
        de todos los puntos en su cluster
   
   d) Repetir b) y c) hasta que:
      - Los centroides no cambien significativamente, O
      - Se alcance el número máximo de iteraciones

3. DISTANCIA EUCLIDIANA:
   Para dos puntos p1=(x1,y1) y p2=(x2,y2):
   distancia = sqrt((x2-x1)² + (y2-y1)²)

4. VENTAJAS:
   - Simple de implementar y entender
   - Rápido para grandes conjuntos de datos
   - Funciona bien cuando los clusters son esféricos

5. LIMITACIONES:
   - Necesitas especificar K de antemano
   - Sensible a la inicialización
   - Puede quedar atrapado en mínimos locales
""")


# ===========================================
# PROGRAMA PRINCIPAL
# ===========================================

if __name__ == "__main__":
    print("="*50)
    print("IMPLEMENTACIÓN DE K-MEANS DESDE CERO")
    print("="*50)
    
    # Explicar el algoritmo
    explicar_algoritmo()
    
    # Ejecutar ejemplo simple
    ejemplo_simple()
    
    # Ejecutar ejemplo aleatorio
    ejemplo_aleatorio()
    
    print("\n" + "="*50)
    print("PROGRAMA TERMINADO")
    print("="*50)
