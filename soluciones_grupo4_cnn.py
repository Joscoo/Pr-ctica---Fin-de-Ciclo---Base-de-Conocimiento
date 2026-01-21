"""
===========================================
SOLUCIONES DE PRUEBAS PROPUESTAS
GRUPO 4: REDES CONVOLUCIONALES (CNN)
===========================================
"""

# ===========================================
# PRUEBA 4A: Convolución 2D Manual
# ===========================================

print("="*60)
print("PRUEBA 4A: Convolución 2D Manual")
print("="*60)

# --- DATOS ---
imagen = [
    [1, 2, 3, 0],
    [0, 1, 2, 3],
    [3, 0, 1, 2],
    [2, 3, 0, 1]
]

kernel = [
    [1, 0],
    [0, -1]
]

# --- FUNCIONES ---
def aplicar_convolucion(imagen, kernel):
    """
    Aplica convolución 2D sin padding
    """
    altura_img = len(imagen)
    ancho_img = len(imagen[0])
    altura_kernel = len(kernel)
    ancho_kernel = len(kernel[0])
    
    # Tamaño de salida (sin padding)
    altura_salida = altura_img - altura_kernel + 1
    ancho_salida = ancho_img - ancho_kernel + 1
    
    resultado = []
    
    # Recorrer posiciones válidas
    for i in range(altura_salida):
        fila_resultado = []
        for j in range(ancho_salida):
            # Aplicar kernel en esta posición
            suma = 0
            for ki in range(altura_kernel):
                for kj in range(ancho_kernel):
                    suma += imagen[i + ki][j + kj] * kernel[ki][kj]
            fila_resultado.append(suma)
        resultado.append(fila_resultado)
    
    return resultado

def imprimir_matriz(matriz, nombre):
    """Imprime una matriz con formato bonito"""
    print(f"\n{nombre}:")
    for fila in matriz:
        print("  ", fila)

# --- LÓGICA ---
imprimir_matriz(imagen, "Imagen original (4x4)")
imprimir_matriz(kernel, "Kernel (2x2)")

print(f"\nDimensiones:")
print(f"  Imagen: {len(imagen)}x{len(imagen[0])}")
print(f"  Kernel: {len(kernel)}x{len(kernel[0])}")
print(f"  Salida esperada: {len(imagen)-len(kernel)+1}x{len(imagen[0])-len(kernel[0])+1}")

# Aplicar convolución
resultado = aplicar_convolucion(imagen, kernel)

imprimir_matriz(resultado, "Resultado de convolución (3x3)")

# Mostrar cálculo detallado de primera posición
print("\n--- Ejemplo de cálculo (posición [0,0]) ---")
print("Región de imagen:")
print(f"  [{imagen[0][0]}, {imagen[0][1]}]")
print(f"  [{imagen[1][0]}, {imagen[1][1]}]")
print("\nKernel:")
print(f"  [{kernel[0][0]}, {kernel[0][1]}]")
print(f"  [{kernel[1][0]}, {kernel[1][1]}]")
print("\nCálculo:")
print(f"  ({imagen[0][0]}*{kernel[0][0]}) + ({imagen[0][1]}*{kernel[0][1]}) + ({imagen[1][0]}*{kernel[1][0]}) + ({imagen[1][1]}*{kernel[1][1]})")
print(f"  = {imagen[0][0]*kernel[0][0]} + {imagen[0][1]*kernel[0][1]} + {imagen[1][0]*kernel[1][0]} + {imagen[1][1]*kernel[1][1]}")
print(f"  = {resultado[0][0]}")

print("\n💡 Interpretación:")
print("Este kernel detecta bordes diagonales:")
print("  - Valores positivos: borde diagonal de arriba-izquierda")
print("  - Valores negativos: borde diagonal de abajo-derecha")


# ===========================================
# PRUEBA 4B: Max Pooling
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 4B: Max Pooling 2x2")
print("="*60)

# --- DATOS ---
feature_map = [
    [1, 3, 2, 4],
    [5, 6, 1, 2],
    [7, 2, 8, 3],
    [1, 4, 5, 9]
]

# --- FUNCIONES ---
def max_pooling_2x2(feature_map, tamano_ventana=2, stride=2):
    """
    Aplica max pooling con ventana especificada
    """
    altura = len(feature_map)
    ancho = len(feature_map[0])
    
    resultado = []
    
    # Recorrer con stride
    for i in range(0, altura, stride):
        fila_resultado = []
        for j in range(0, ancho, stride):
            # Extraer ventana
            ventana_valores = []
            for vi in range(tamano_ventana):
                for vj in range(tamano_ventana):
                    if i + vi < altura and j + vj < ancho:
                        ventana_valores.append(feature_map[i + vi][j + vj])
            
            # Obtener máximo
            maximo = max(ventana_valores)
            fila_resultado.append(maximo)
        
        resultado.append(fila_resultado)
    
    return resultado

# --- LÓGICA ---
imprimir_matriz(feature_map, "Feature Map original (4x4)")

print(f"\nParámetros:")
print(f"  Tamaño de ventana: 2x2")
print(f"  Stride: 2")

# Aplicar max pooling
resultado_pooling = max_pooling_2x2(feature_map)

imprimir_matriz(resultado_pooling, "Resultado Max Pooling (2x2)")

# Mostrar cálculo detallado
print("\n--- Cálculos detallados ---")
print("\nVentana [0:2, 0:2]:")
print(f"  {feature_map[0][0]}  {feature_map[0][1]}")
print(f"  {feature_map[1][0]}  {feature_map[1][1]}")
print(f"  Max = {max([feature_map[0][0], feature_map[0][1], feature_map[1][0], feature_map[1][1]])}")

print("\nVentana [0:2, 2:4]:")
print(f"  {feature_map[0][2]}  {feature_map[0][3]}")
print(f"  {feature_map[1][2]}  {feature_map[1][3]}")
print(f"  Max = {max([feature_map[0][2], feature_map[0][3], feature_map[1][2], feature_map[1][3]])}")

print("\nVentana [2:4, 0:2]:")
print(f"  {feature_map[2][0]}  {feature_map[2][1]}")
print(f"  {feature_map[3][0]}  {feature_map[3][1]}")
print(f"  Max = {max([feature_map[2][0], feature_map[2][1], feature_map[3][0], feature_map[3][1]])}")

print("\nVentana [2:4, 2:4]:")
print(f"  {feature_map[2][2]}  {feature_map[2][3]}")
print(f"  {feature_map[3][2]}  {feature_map[3][3]}")
print(f"  Max = {max([feature_map[2][2], feature_map[2][3], feature_map[3][2], feature_map[3][3]])}")

print("\n💡 Propósitos del Max Pooling:")
print("  1. Reducir dimensionalidad (4x4 → 2x2)")
print("  2. Reducir parámetros y cómputo")
print("  3. Proporcionar invariancia a pequeñas traslaciones")
print("  4. Mantener características más prominentes")


# ===========================================
# PRUEBA 4C: Función ReLU
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 4C: Función de Activación ReLU")
print("="*60)

# --- DATOS ---
valores = [
    [-2, 3, -1, 5],
    [0, -4, 2, 1],
    [-3, 7, 0, -5]
]

# --- FUNCIONES ---
def relu(x):
    """Función ReLU: max(0, x)"""
    return max(0, x)

def aplicar_relu_matriz(matriz):
    """Aplica ReLU a toda la matriz"""
    resultado = []
    for fila in matriz:
        fila_resultado = []
        for valor in fila:
            fila_resultado.append(relu(valor))
        resultado.append(fila_resultado)
    return resultado

# --- LÓGICA ---
print("\nFórmula: ReLU(x) = max(0, x)")
print("  - Si x > 0: retorna x")
print("  - Si x ≤ 0: retorna 0")

imprimir_matriz(valores, "Valores originales")

# Aplicar ReLU
resultado_relu = aplicar_relu_matriz(valores)

imprimir_matriz(resultado_relu, "Después de ReLU")

# Comparación lado a lado
print("\n--- Comparación elemento por elemento ---")
print(f"{'Original':<12} -> {'ReLU':<12}")
print("-" * 30)
for i in range(len(valores)):
    for j in range(len(valores[i])):
        orig = valores[i][j]
        relu_val = resultado_relu[i][j]
        cambio = " (eliminado)" if orig < 0 else " (conservado)"
        print(f"{orig:<12} -> {relu_val:<12} {cambio}")

print("\n💡 ¿Por qué usar ReLU en CNNs?")
print("  1. Introduce no-linealidad (permite aprender patrones complejos)")
print("  2. Computacionalmente eficiente (solo comparación)")
print("  3. No sufre de vanishing gradient como sigmoide/tanh")
print("  4. Sparsity: muchos valores se vuelven 0 (activaciones dispersas)")
print("  5. Converge más rápido en entrenamiento")


# ===========================================
# EJEMPLO ADICIONAL: Pipeline CNN Completo
# ===========================================

print("\n\n" + "="*60)
print("EJEMPLO ADICIONAL: Pipeline CNN Mini Completo")
print("="*60)

print("\nSimulando: Imagen -> Convolución -> ReLU -> Max Pooling")

# Imagen 4x4
imagen_pipeline = [
    [1, 0, 2, 1],
    [0, 3, 1, 0],
    [2, 1, 0, 2],
    [1, 0, 3, 1]
]

# Kernel detector de bordes verticales
kernel_vertical = [
    [-1, 1],
    [-1, 1]
]

print("\n--- PASO 1: Imagen Original ---")
imprimir_matriz(imagen_pipeline, "Imagen (4x4)")

print("\n--- PASO 2: Convolución ---")
imprimir_matriz(kernel_vertical, "Kernel detector bordes verticales (2x2)")
conv_resultado = aplicar_convolucion(imagen_pipeline, kernel_vertical)
imprimir_matriz(conv_resultado, "Resultado convolución (3x3)")

print("\n--- PASO 3: Activación ReLU ---")
relu_resultado = aplicar_relu_matriz(conv_resultado)
imprimir_matriz(relu_resultado, "Después de ReLU (3x3)")

print("\n--- PASO 4: Max Pooling ---")
# Aplicar max pooling aproximado (tomando regiones)
pooling_final = [
    [max(relu_resultado[0][0], relu_resultado[0][1], relu_resultado[1][0], relu_resultado[1][1]),
     max(relu_resultado[0][1], relu_resultado[0][2], relu_resultado[1][1], relu_resultado[1][2])],
    [max(relu_resultado[1][0], relu_resultado[1][1], relu_resultado[2][0], relu_resultado[2][1]),
     max(relu_resultado[1][1], relu_resultado[1][2], relu_resultado[2][1], relu_resultado[2][2])]
]
imprimir_matriz(pooling_final, "Feature map final (2x2)")

print("\n✓ Pipeline completo:")
print("  4x4 → [Conv] → 3x3 → [ReLU] → 3x3 → [Pool] → 2x2")
print("  Reducción: 16 → 4 valores (75% reducción)")

print("\n" + "="*60)
print("FIN DE SOLUCIONES GRUPO 4")
print("="*60)
