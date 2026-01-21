"""
===========================================
PRUEBA INTEGRADORA - NIVEL AVANZADO
Mini Red Neuronal de 2 Capas
===========================================
"""

import math

print("="*70)
print("PRUEBA INTEGRADORA: MINI RED NEURONAL (2 CAPAS)")
print("="*70)

# ===========================================
# DATOS
# ===========================================

# Entrada (2 características)
entrada = [0.5, 0.8]

# Capa oculta: 2 neuronas, cada una con 2 pesos
W1 = [
    [0.2, 0.5],  # Pesos neurona oculta 1
    [0.3, 0.4]   # Pesos neurona oculta 2
]
b1 = [0.1, 0.2]  # Bias capa oculta

# Capa salida: 1 neurona con 2 pesos (una entrada por neurona oculta)
W2 = [[0.6, 0.7]]
b2 = [0.3]

# ===========================================
# FUNCIONES
# ===========================================

def sigmoide(x):
    """Función sigmoide: σ(x) = 1 / (1 + e^(-x))"""
    try:
        return 1 / (1 + math.exp(-x))
    except OverflowError:
        # Si x es muy negativo, exp(-x) → infinito
        return 0.0 if x < 0 else 1.0

def producto_punto(vector, pesos):
    """Calcula el producto punto entre vector y pesos"""
    return sum(vector[i] * pesos[i] for i in range(len(vector)))

def forward_neurona(entrada, pesos, bias):
    """Forward pass de una neurona: suma ponderada + bias + activación"""
    z = producto_punto(entrada, pesos) + bias
    a = sigmoide(z)
    return z, a

# ===========================================
# ARQUITECTURA DE LA RED
# ===========================================

print("\nArquitectura de la red:")
print("""
    Entrada (2)  →  Capa Oculta (2)  →  Capa Salida (1)
    
         x₁ ──┐
              ├──→ h₁ ──┐
         x₂ ──┘         │
                        ├──→ y
              ┌──→ h₂ ──┘
         x₁ ──┤
              └── x₂
""")

print(f"\nEntrada: {entrada}")
print(f"  x₁ = {entrada[0]}")
print(f"  x₂ = {entrada[1]}")

print(f"\nCapa Oculta (2 neuronas):")
print(f"  Neurona 1: pesos={W1[0]}, bias={b1[0]}")
print(f"  Neurona 2: pesos={W1[1]}, bias={b1[1]}")

print(f"\nCapa Salida (1 neurona):")
print(f"  Neurona salida: pesos={W2[0]}, bias={b2[0]}")

# ===========================================
# FORWARD PASS - CAPA OCULTA
# ===========================================

print("\n" + "="*70)
print("FORWARD PASS - CAPA OCULTA")
print("="*70)

salidas_capa_oculta = []

for i in range(len(W1)):
    print(f"\n--- Neurona Oculta {i+1} ---")
    
    pesos = W1[i]
    bias = b1[i]
    
    print(f"Entrada: {entrada}")
    print(f"Pesos: {pesos}")
    print(f"Bias: {bias}")
    
    # Calcular suma ponderada
    print(f"\n1. Suma ponderada:")
    terminos = [f"({entrada[j]}*{pesos[j]})" for j in range(len(entrada))]
    print(f"   z₁^[{i+1}] = {' + '.join(terminos)} + {bias}")
    
    z, a = forward_neurona(entrada, pesos, bias)
    
    suma_productos = sum(entrada[j] * pesos[j] for j in range(len(entrada)))
    print(f"   z₁^[{i+1}] = {suma_productos} + {bias} = {z}")
    
    print(f"\n2. Activación (sigmoide):")
    print(f"   a₁^[{i+1}] = σ({z:.4f})")
    print(f"   a₁^[{i+1}] = {a:.6f}")
    
    salidas_capa_oculta.append(a)

print(f"\n{'='*70}")
print(f"Salidas de la capa oculta: {[round(x, 6) for x in salidas_capa_oculta]}")
print(f"{'='*70}")

# ===========================================
# FORWARD PASS - CAPA SALIDA
# ===========================================

print("\n" + "="*70)
print("FORWARD PASS - CAPA SALIDA")
print("="*70)

print(f"\n--- Neurona de Salida ---")

pesos_salida = W2[0]
bias_salida = b2[0]

print(f"Entrada (salidas capa oculta): {[round(x, 6) for x in salidas_capa_oculta]}")
print(f"Pesos: {pesos_salida}")
print(f"Bias: {bias_salida}")

print(f"\n1. Suma ponderada:")
terminos_salida = [f"({salidas_capa_oculta[j]:.6f}*{pesos_salida[j]})" for j in range(len(salidas_capa_oculta))]
print(f"   z₂ = {' + '.join(terminos_salida)} + {bias_salida}")

z_salida, salida_final = forward_neurona(salidas_capa_oculta, pesos_salida, bias_salida)

suma_salida = sum(salidas_capa_oculta[j] * pesos_salida[j] for j in range(len(salidas_capa_oculta)))
print(f"   z₂ = {suma_salida:.6f} + {bias_salida} = {z_salida:.6f}")

print(f"\n2. Activación (sigmoide):")
print(f"   ŷ = σ({z_salida:.6f})")
print(f"   ŷ = {salida_final:.6f}")

# ===========================================
# RESULTADO FINAL Y CLASIFICACIÓN
# ===========================================

print("\n" + "="*70)
print("RESULTADO FINAL")
print("="*70)

print(f"\nSalida de la red: {salida_final:.6f}")
print(f"\nUmbral de decisión: 0.5")

if salida_final >= 0.5:
    clase = 1
    confianza = salida_final
    print(f"✓ CLASIFICACIÓN: CLASE 1 (Positiva)")
else:
    clase = 0
    confianza = 1 - salida_final
    print(f"✗ CLASIFICACIÓN: CLASE 0 (Negativa)")

print(f"Confianza: {confianza*100:.2f}%")

# ===========================================
# RESUMEN DEL FLUJO
# ===========================================

print("\n" + "="*70)
print("RESUMEN DEL FLUJO DE DATOS")
print("="*70)

print(f"""
ENTRADA:
  x = {entrada}

CAPA OCULTA:
  h₁ = σ(z₁¹) = σ({z:.4f}) = {salidas_capa_oculta[0]:.6f}
  h₂ = σ(z₁²) = σ({z:.4f}) = {salidas_capa_oculta[1]:.6f}
  
  Vector oculto: h = [{salidas_capa_oculta[0]:.6f}, {salidas_capa_oculta[1]:.6f}]

CAPA SALIDA:
  ŷ = σ(z₂) = σ({z_salida:.6f}) = {salida_final:.6f}

CLASIFICACIÓN:
  Clase predicha: {clase}
  Confianza: {confianza*100:.2f}%
""")

# ===========================================
# ANÁLISIS ADICIONAL
# ===========================================

print("="*70)
print("ANÁLISIS ADICIONAL")
print("="*70)

print("\n1. Flujo de información:")
print(f"   Entrada (2 dim) → Oculta (2 neuronas) → Salida (1 neurona)")
print(f"   2 → 2 → 1")

print("\n2. Parámetros de la red:")
pesos_totales = len(W1[0]) * len(W1) + len(W2[0]) * len(W2)
bias_totales = len(b1) + len(b2)
parametros_totales = pesos_totales + bias_totales
print(f"   Pesos capa oculta: {len(W1[0]) * len(W1)} ({len(W1)} neuronas × {len(W1[0])} entradas)")
print(f"   Bias capa oculta: {len(b1)}")
print(f"   Pesos capa salida: {len(W2[0]) * len(W2)} ({len(W2)} neuronas × {len(W2[0])} entradas)")
print(f"   Bias capa salida: {len(b2)}")
print(f"   TOTAL: {parametros_totales} parámetros")

print("\n3. Funciones de activación:")
print(f"   Capa oculta: Sigmoide (rango 0-1)")
print(f"   Capa salida: Sigmoide (rango 0-1)")

print("\n4. Tipo de problema:")
print(f"   Clasificación binaria")
print(f"   Salida interpretable como probabilidad")

# ===========================================
# PRUEBA CON DIFERENTES ENTRADAS
# ===========================================

print("\n" + "="*70)
print("PROBANDO CON DIFERENTES ENTRADAS")
print("="*70)

entradas_prueba = [
    [0.0, 0.0],
    [0.0, 1.0],
    [1.0, 0.0],
    [1.0, 1.0],
    [0.5, 0.5]
]

print(f"\n{'Entrada':<15} {'Oculta 1':<12} {'Oculta 2':<12} {'Salida':<12} {'Clase'}")
print("-"*70)

for entrada_test in entradas_prueba:
    # Capa oculta
    h1_z, h1_a = forward_neurona(entrada_test, W1[0], b1[0])
    h2_z, h2_a = forward_neurona(entrada_test, W1[1], b1[1])
    
    # Capa salida
    salida_oculta = [h1_a, h2_a]
    z_out, y_out = forward_neurona(salida_oculta, W2[0], b2[0])
    
    clase_pred = 1 if y_out >= 0.5 else 0
    
    print(f"{str(entrada_test):<15} {h1_a:<12.4f} {h2_a:<12.4f} {y_out:<12.6f} {clase_pred}")

print("\n" + "="*70)
print("¡PRUEBA COMPLETADA EXITOSAMENTE!")
print("="*70)

print("""
💡 CONCEPTOS CLAVE DEMOSTRADOS:

1. Forward Propagation en red multicapa
2. Cálculo de suma ponderada (producto punto)
3. Aplicación de función de activación (sigmoide)
4. Flujo de información entre capas
5. Clasificación binaria con threshold
6. Conteo de parámetros entrenables
7. Evaluación con múltiples entradas

Este es el fundamento de redes neuronales más profundas.
Para entrenar, se necesitaría Backpropagation (no incluido aquí).
""")
