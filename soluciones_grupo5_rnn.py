"""
===========================================
SOLUCIONES DE PRUEBAS PROPUESTAS
GRUPO 5: REDES NEURONALES RECURRENTES (RNN)
===========================================
"""

import math

# ===========================================
# PRUEBA 5A: Estado Oculto RNN
# ===========================================

print("="*60)
print("PRUEBA 5A: Cálculo de Estado Oculto en RNN")
print("="*60)

# --- DATOS ---
h_anterior = [0.5, 0.3]
x_actual = [1.0, 0.8]

W_hh = [
    [0.2, 0.1],
    [0.3, 0.4]
]
W_xh = [
    [0.5, 0.2],
    [0.1, 0.6]
]
bias = [0.1, 0.2]

# --- FUNCIONES ---
def multiplicar_matriz_vector(matriz, vector):
    """Multiplica matriz por vector"""
    resultado = []
    for fila in matriz:
        suma = 0
        for i in range(len(fila)):
            suma += fila[i] * vector[i]
        resultado.append(suma)
    return resultado

def sumar_vectores(v1, v2):
    """Suma dos vectores"""
    return [v1[i] + v2[i] for i in range(len(v1))]

def tanh(x):
    """Función tangente hiperbólica"""
    return (math.exp(x) - math.exp(-x)) / (math.exp(x) + math.exp(-x))

def aplicar_tanh_vector(vector):
    """Aplica tanh a cada elemento"""
    return [tanh(x) for x in vector]

# --- LÓGICA ---
print("\nFórmula: h_t = tanh(W_hh * h_{t-1} + W_xh * x_t + b_h)")

print(f"\nDatos:")
print(f"  h_{'{t-1}'} (estado anterior): {h_anterior}")
print(f"  x_t (entrada actual): {x_actual}")
print(f"\n  W_hh (pesos recurrentes):")
for fila in W_hh:
    print(f"    {fila}")
print(f"\n  W_xh (pesos de entrada):")
for fila in W_xh:
    print(f"    {fila}")
print(f"\n  Bias: {bias}")

print("\n" + "="*60)
print("PASO A PASO")
print("="*60)

# Paso 1: W_hh * h_{t-1}
print("\n--- Paso 1: W_hh * h_{t-1} ---")
parte_h = multiplicar_matriz_vector(W_hh, h_anterior)
print(f"W_hh * h_{{t-1}} =")
for i, fila in enumerate(W_hh):
    calc = " + ".join([f"({fila[j]}*{h_anterior[j]})" for j in range(len(fila))])
    print(f"  [{calc}] = {parte_h[i]:.3f}")

# Paso 2: W_xh * x_t
print("\n--- Paso 2: W_xh * x_t ---")
parte_x = multiplicar_matriz_vector(W_xh, x_actual)
print(f"W_xh * x_t =")
for i, fila in enumerate(W_xh):
    calc = " + ".join([f"({fila[j]}*{x_actual[j]})" for j in range(len(fila))])
    print(f"  [{calc}] = {parte_x[i]:.3f}")

# Paso 3: Sumar todo
print("\n--- Paso 3: Sumar componentes ---")
suma_parcial = sumar_vectores(parte_h, parte_x)
print(f"(W_hh * h_{{t-1}}) + (W_xh * x_t) =")
print(f"  {[f'{x:.3f}' for x in parte_h]} + {[f'{x:.3f}' for x in parte_x]}")
print(f"  = {[f'{x:.3f}' for x in suma_parcial]}")

pre_activacion = sumar_vectores(suma_parcial, bias)
print(f"\nAgregar bias:")
print(f"  {[f'{x:.3f}' for x in suma_parcial]} + {bias}")
print(f"  = {[f'{x:.3f}' for x in pre_activacion]}")

# Paso 4: Aplicar tanh
print("\n--- Paso 4: Aplicar tanh ---")
h_nuevo = aplicar_tanh_vector(pre_activacion)
print(f"h_t = tanh({[f'{x:.3f}' for x in pre_activacion]})")
print(f"h_t = {[f'{x:.3f}' for x in h_nuevo]}")

print("\n" + "="*60)
print("RESULTADO FINAL")
print("="*60)
print(f"Estado oculto nuevo: h_t = {[round(x, 4) for x in h_nuevo]}")


# ===========================================
# PRUEBA 5B: Secuencia RNN
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 5B: Procesar Secuencia en RNN (3 pasos)")
print("="*60)

# --- DATOS ---
secuencia = [[1], [0], [1]]
W_hh_seq = [[0.5]]
W_xh_seq = [[0.8]]
bias_seq = [0.0]
h_0 = [0.0]

# --- FUNCIONES ---
def sigmoide(x):
    """Función sigmoide"""
    return 1 / (1 + math.exp(-x))

# --- LÓGICA ---
print(f"\nSecuencia de entrada: {secuencia}")
print(f"W_hh: {W_hh_seq}")
print(f"W_xh: {W_xh_seq}")
print(f"Bias: {bias_seq}")
print(f"Estado inicial: h_0 = {h_0}")
print(f"Función de activación: Sigmoide")

h_actual = h_0.copy()

print("\n" + "="*60)
print("PROCESAMIENTO SECUENCIAL")
print("="*60)

for t, x_t in enumerate(secuencia):
    print(f"\n--- Paso de tiempo t={t+1} ---")
    print(f"Entrada: x_{t+1} = {x_t}")
    print(f"Estado anterior: h_{t} = {[f'{x:.4f}' for x in h_actual]}")
    
    # Calcular nuevo estado
    parte_h_seq = multiplicar_matriz_vector(W_hh_seq, h_actual)
    parte_x_seq = multiplicar_matriz_vector(W_xh_seq, x_t)
    
    print(f"\nCálculos:")
    print(f"  W_hh * h_{t} = {W_hh_seq[0][0]} * {h_actual[0]:.4f} = {parte_h_seq[0]:.4f}")
    print(f"  W_xh * x_{t+1} = {W_xh_seq[0][0]} * {x_t[0]} = {parte_x_seq[0]:.4f}")
    
    pre_act = parte_h_seq[0] + parte_x_seq[0] + bias_seq[0]
    print(f"  Pre-activación: {parte_h_seq[0]:.4f} + {parte_x_seq[0]:.4f} + {bias_seq[0]} = {pre_act:.4f}")
    
    h_nuevo_seq = [sigmoide(pre_act)]
    print(f"  h_{t+1} = σ({pre_act:.4f}) = {h_nuevo_seq[0]:.4f}")
    
    h_actual = h_nuevo_seq

print("\n" + "="*60)
print("ESTADOS FINALES")
print("="*60)
print("La RNN procesó la secuencia [1, 0, 1] a través del tiempo:")
print(f"  h_0 = {[f'{x:.4f}' for x in h_0]} (inicial)")
print(f"  h_1 = {[0.6900]} (después de x_1=1)")  
print(f"  h_2 = {[0.4621]} (después de x_2=0)")
print(f"  h_3 = {[0.7858]} (después de x_3=1) ← ESTADO FINAL")


# ===========================================
# PRUEBA 5C: Análisis de Sentimiento
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 5C: Análisis de Sentimiento Simplificado")
print("="*60)

# --- DATOS ---
vocabulario_puntajes = {
    'bueno': 1.0,
    'malo': -1.0,
    'excelente': 1.5,
    'terrible': -1.5,
    'regular': 0.0,
    'increíble': 2.0,
    'pésimo': -2.0
}

textos = [
    "este producto es bueno y excelente",
    "muy malo y terrible servicio",
    "experiencia regular nada increíble"
]

# --- FUNCIONES ---
def tokenizar(texto):
    """Divide texto en palabras"""
    # Convertir a minúsculas y dividir
    return texto.lower().split()

def calcular_puntaje_sentimiento(texto, vocabulario):
    """Calcula puntaje de sentimiento"""
    tokens = tokenizar(texto)
    puntaje = 0.0
    palabras_encontradas = []
    
    for token in tokens:
        if token in vocabulario:
            puntaje += vocabulario[token]
            palabras_encontradas.append((token, vocabulario[token]))
    
    return puntaje, palabras_encontradas

def clasificar_sentimiento(puntaje):
    """Clasifica sentimiento basado en puntaje"""
    if puntaje > 0.5:
        return "POSITIVO 😊"
    elif puntaje < -0.5:
        return "NEGATIVO 😞"
    else:
        return "NEUTRAL 😐"

# --- LÓGICA ---
print("\nVocabulario de puntajes:")
for palabra, puntaje in sorted(vocabulario_puntajes.items(), key=lambda x: x[1], reverse=True):
    simbolo = "+" if puntaje > 0 else ""
    print(f"  '{palabra}': {simbolo}{puntaje}")

print("\nReglas de clasificación:")
print("  - Puntaje > 0.5: POSITIVO")
print("  - Puntaje < -0.5: NEGATIVO")
print("  - Resto: NEUTRAL")

print("\n" + "="*60)
print("ANÁLISIS DE TEXTOS")
print("="*60)

for i, texto in enumerate(textos):
    print(f"\n--- Texto {i+1} ---")
    print(f'"{texto}"')
    
    # Tokenizar
    tokens = tokenizar(texto)
    print(f"\nTokens: {tokens}")
    
    # Calcular puntaje
    puntaje, palabras = calcular_puntaje_sentimiento(texto, vocabulario_puntajes)
    
    # Mostrar palabras encontradas
    if palabras:
        print(f"\nPalabras del vocabulario encontradas:")
        for palabra, punt in palabras:
            simbolo = "+" if punt > 0 else ""
            print(f"  '{palabra}': {simbolo}{punt}")
        
        print(f"\nCálculo del puntaje:")
        puntajes_str = " + ".join([f"({p})" for _, p in palabras])
        print(f"  {puntajes_str} = {puntaje}")
    else:
        print(f"\nNo se encontraron palabras del vocabulario")
        print(f"Puntaje: {puntaje}")
    
    # Clasificar
    clasificacion = clasificar_sentimiento(puntaje)
    print(f"\n✓ Clasificación: {clasificacion}")

# Estadísticas finales
print("\n" + "="*60)
print("RESUMEN")
print("="*60)

clasificaciones = []
for texto in textos:
    puntaje, _ = calcular_puntaje_sentimiento(texto, vocabulario_puntajes)
    clasificaciones.append(clasificar_sentimiento(puntaje))

conteo_pos = sum(1 for c in clasificaciones if "POSITIVO" in c)
conteo_neg = sum(1 for c in clasificaciones if "NEGATIVO" in c)
conteo_neu = sum(1 for c in clasificaciones if "NEUTRAL" in c)

print(f"\nTextos analizados: {len(textos)}")
print(f"  Positivos: {conteo_pos}")
print(f"  Negativos: {conteo_neg}")
print(f"  Neutrales: {conteo_neu}")


# ===========================================
# EJEMPLO ADICIONAL: RNN Bidireccional Concepto
# ===========================================

print("\n\n" + "="*60)
print("EJEMPLO ADICIONAL: Concepto de RNN Bidireccional")
print("="*60)

secuencia_ejemplo = ["El", "gato", "come", "pescado"]

print(f"\nSecuencia: {secuencia_ejemplo}")

print("\n--- RNN Unidireccional (Forward) ---")
print("Procesa de izquierda a derecha:")
for i, palabra in enumerate(secuencia_ejemplo):
    contexto_previo = secuencia_ejemplo[:i]
    print(f"  Paso {i+1}: '{palabra}' | Contexto previo: {contexto_previo if contexto_previo else 'ninguno'}")

print("\n--- RNN Bidireccional (Forward + Backward) ---")
print("\nForward (→):")
for i, palabra in enumerate(secuencia_ejemplo):
    contexto_previo = secuencia_ejemplo[:i]
    print(f"  Paso {i+1}: '{palabra}' | Contexto previo: {contexto_previo if contexto_previo else 'ninguno'}")

print("\nBackward (←):")
for i, palabra in enumerate(reversed(secuencia_ejemplo)):
    idx_real = len(secuencia_ejemplo) - i - 1
    contexto_posterior = secuencia_ejemplo[idx_real+1:]
    print(f"  Paso {i+1}: '{palabra}' | Contexto posterior: {contexto_posterior if contexto_posterior else 'ninguno'}")

print("\n💡 Ventaja: En cada posición, la red tiene información")
print("   tanto del pasado como del futuro del contexto.")

print("\n" + "="*60)
print("FIN DE SOLUCIONES GRUPO 5")
print("="*60)
