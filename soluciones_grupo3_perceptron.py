"""
===========================================
SOLUCIONES DE PRUEBAS PROPUESTAS
GRUPO 3: REDES NEURONALES (PERCEPTRÓN)
===========================================
"""

import math

# ===========================================
# PRUEBA 3A: Perceptrón Simple
# ===========================================

print("="*60)
print("PRUEBA 3A: Perceptrón Simple - Clasificación Estudiantes")
print("="*60)

# --- DATOS ---
estudiantes = [
    [6, 85],   # [horas_estudio, % asistencia]
    [2, 60],
    [8, 95],
    [3, 70],
    [7, 90]
]
pesos = [0.4, 0.3]
bias = -25.0

# --- FUNCIONES ---
def funcion_escalon(z):
    """Función de activación escalón (threshold = 0)"""
    return 1 if z >= 0 else 0

# --- LÓGICA ---
print("\nCaracterísticas: [horas_estudio, % asistencia]")
print(f"Pesos: {pesos}")
print(f"Bias: {bias}")
print(f"Función de activación: Escalón (threshold = 0)")

print("\n" + "-"*70)
print(f"{'Estudiante':<12} {'Entrada':<15} {'Suma Pond.':<12} {'Activación':<12} {'Resultado'}")
print("-"*70)

for i, entrada in enumerate(estudiantes):
    # Calcular suma ponderada
    suma_ponderada = 0
    for j in range(len(entrada)):
        suma_ponderada += entrada[j] * pesos[j]
    
    # Agregar bias
    z = suma_ponderada + bias
    
    # Aplicar función de activación
    salida = funcion_escalon(z)
    
    resultado = "APROBADO ✓" if salida == 1 else "REPROBADO ✗"
    
    print(f"E{i+1:<11} {str(entrada):<15} {z:<12.2f} {salida:<12} {resultado}")
    
    # Mostrar detalle del primero
    if i == 0:
        print(f"  └─> Cálculo: ({entrada[0]}*{pesos[0]}) + ({entrada[1]}*{pesos[1]}) + {bias}")
        print(f"  └─> = {entrada[0]*pesos[0]} + {entrada[1]*pesos[1]} + {bias} = {z:.2f}")

print("-"*70)

# Análisis
aprobados = sum(1 for e in estudiantes if funcion_escalon(sum(e[j]*pesos[j] for j in range(len(e))) + bias) == 1)
print(f"\nResumen: {aprobados}/{len(estudiantes)} estudiantes aprobados")


# ===========================================
# PRUEBA 3B: Función Sigmoide
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 3B: Función de Activación Sigmoide")
print("="*60)

# --- DATOS ---
valores = [-2, -1, 0, 1, 2, 5]

# --- FUNCIONES ---
def sigmoide(x):
    """Función sigmoide: σ(x) = 1 / (1 + e^(-x))"""
    return 1 / (1 + math.exp(-x))

# --- LÓGICA ---
print("\nFórmula: σ(x) = 1 / (1 + e^(-x))")
print("Rango de salida: (0, 1)")
print("\nCaracterísticas:")
print("  - σ(0) = 0.5 (punto medio)")
print("  - σ(x) → 1 cuando x → +∞")
print("  - σ(x) → 0 cuando x → -∞")

print("\n" + "-"*50)
print(f"{'Entrada (x)':<15} {'e^(-x)':<15} {'σ(x)':<15}")
print("-"*50)

for x in valores:
    e_menos_x = math.exp(-x)
    sigma = sigmoide(x)
    print(f"{x:<15} {e_menos_x:<15.4f} {sigma:<15.6f}")

print("-"*50)

print("\n💡 Interpretación:")
print("  - Valores negativos grandes → salida cercana a 0")
print("  - Valor 0 → salida de 0.5")
print("  - Valores positivos grandes → salida cercana a 1")
print("  - Útil para clasificación binaria probabilística")


# ===========================================
# PRUEBA 3C: Perceptrón Multi-Entrada
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 3C: Perceptrón con 4 Entradas")
print("="*60)

# --- DATOS ---
entrada = [0.5, 0.8, 0.3, 0.9]
pesos = [0.2, 0.5, -0.3, 0.4]
bias = -0.5

# --- LÓGICA ---
print(f"\nEntrada (x): {entrada}")
print(f"Pesos (w): {pesos}")
print(f"Bias (b): {bias}")

print("\n--- Paso 1: Producto Punto (dot product) ---")
print("w · x = w₁x₁ + w₂x₂ + w₃x₃ + w₄x₄")

producto_punto = 0
detalles = []

for i in range(len(entrada)):
    producto_parcial = entrada[i] * pesos[i]
    producto_punto += producto_parcial
    detalles.append(f"({pesos[i]}*{entrada[i]}) = {producto_parcial}")

print(" + ".join(detalles))
print(f"= {producto_punto}")

print("\n--- Paso 2: Agregar Bias ---")
z = producto_punto + bias
print(f"z = (w · x) + b")
print(f"z = {producto_punto} + {bias}")
print(f"z = {z}")

print("\n--- Paso 3: Función de Activación (Escalón) ---")
print(f"f(z) = 1 si z ≥ 0, sino 0")
salida = funcion_escalon(z)
print(f"f({z}) = {salida}")

print("\n--- RESULTADO FINAL ---")
if salida == 1:
    print("✓ Clasificación: CLASE POSITIVA (1)")
else:
    print("✗ Clasificación: CLASE NEGATIVA (0)")

print(f"\nInterpretación: Como z = {z:.3f} < 0, la neurona se desactiva.")


# ===========================================
# EJEMPLO ADICIONAL: Perceptrón con Sigmoide
# ===========================================

print("\n\n" + "="*60)
print("EJEMPLO ADICIONAL: Perceptrón con Activación Sigmoide")
print("="*60)

# --- DATOS ---
entrada_sig = [1.0, 0.5]
pesos_sig = [0.8, -0.3]
bias_sig = 0.2

print(f"\nEntrada: {entrada_sig}")
print(f"Pesos: {pesos_sig}")
print(f"Bias: {bias_sig}")

# Calcular suma ponderada
z_sig = sum(entrada_sig[i] * pesos_sig[i] for i in range(len(entrada_sig))) + bias_sig

print(f"\n--- Cálculo ---")
print(f"z = ({entrada_sig[0]}*{pesos_sig[0]}) + ({entrada_sig[1]}*{pesos_sig[1]}) + {bias_sig}")
print(f"z = {entrada_sig[0]*pesos_sig[0]} + {entrada_sig[1]*pesos_sig[1]} + {bias_sig}")
print(f"z = {z_sig}")

# Aplicar sigmoide
salida_sig = sigmoide(z_sig)

print(f"\n--- Activación Sigmoide ---")
print(f"σ(z) = σ({z_sig})")
print(f"σ(z) = {salida_sig:.6f}")

print(f"\n--- Interpretación ---")
print(f"Probabilidad de clase positiva: {salida_sig*100:.2f}%")
if salida_sig >= 0.5:
    print(f"Clasificación: POSITIVA (probabilidad ≥ 50%)")
else:
    print(f"Clasificación: NEGATIVA (probabilidad < 50%)")


# ===========================================
# EJEMPLO ADICIONAL: Neurona con Múltiples Patrones
# ===========================================

print("\n\n" + "="*60)
print("EJEMPLO ADICIONAL: Evaluar Múltiples Patrones")
print("="*60)

# Compuerta lógica AND
print("\nSimulando compuerta lógica AND:")
print("Objetivo: salida 1 solo si AMBAS entradas son 1")

pesos_and = [0.5, 0.5]
bias_and = -0.7

patrones_and = [
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
]

print(f"\nPesos: {pesos_and}, Bias: {bias_and}")
print("\n" + "-"*40)
print(f"{'Entrada':<12} {'z':<12} {'Salida':<12}")
print("-"*40)

for patron in patrones_and:
    z_and = sum(patron[i] * pesos_and[i] for i in range(len(patron))) + bias_and
    salida_and = funcion_escalon(z_and)
    print(f"{str(patron):<12} {z_and:<12.2f} {salida_and:<12}")

print("-"*40)
print("\n✓ La neurona aprendió la compuerta AND correctamente")
print("  Solo [1,1] produce salida 1")

print("\n" + "="*60)
print("FIN DE SOLUCIONES GRUPO 3")
print("="*60)
