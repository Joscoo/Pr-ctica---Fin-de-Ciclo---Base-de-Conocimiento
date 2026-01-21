"""
===========================================
SOLUCIONES DE PRUEBAS PROPUESTAS
GRUPO 2: REINFORCEMENT LEARNING
===========================================
"""

import random

# ===========================================
# PRUEBA 2A: Q-Learning - Actualización
# ===========================================

print("="*60)
print("PRUEBA 2A: Actualización de Q-Table")
print("="*60)

# --- DATOS ---
Q_table = [
    [0.0, 0.0, 0.0],  # Estado 0
    [0.5, 0.3, 0.2],  # Estado 1
    [0.1, 0.8, 0.4]   # Estado 2
]
estado_actual = 0
accion = 1
recompensa = 10
siguiente_estado = 1
alpha = 0.1  # Tasa de aprendizaje
gamma = 0.9  # Factor de descuento

# --- LÓGICA ---
print("\n--- Q-Table ANTES de actualización ---")
for i, fila in enumerate(Q_table):
    print(f"Estado {i}: {fila}")

print(f"\nTransición: Estado {estado_actual} --[acción {accion}]--> Estado {siguiente_estado}")
print(f"Recompensa recibida: {recompensa}")
print(f"Parámetros: α={alpha}, γ={gamma}")

# Obtener valor Q actual
Q_actual = Q_table[estado_actual][accion]
print(f"\nQ({estado_actual},{accion}) actual = {Q_actual}")

# Obtener máximo Q del siguiente estado
Q_siguiente_max = max(Q_table[siguiente_estado])
print(f"max Q({siguiente_estado}, a') = {Q_siguiente_max}")

# Calcular objetivo
objetivo = recompensa + gamma * Q_siguiente_max
print(f"\nObjetivo = r + γ * max Q(s',a')")
print(f"Objetivo = {recompensa} + {gamma} * {Q_siguiente_max}")
print(f"Objetivo = {objetivo}")

# Calcular delta
delta = objetivo - Q_actual
print(f"\nDelta = Objetivo - Q_actual")
print(f"Delta = {objetivo} - {Q_actual}")
print(f"Delta = {delta}")

# Actualizar valor Q
Q_nuevo = Q_actual + alpha * delta
print(f"\nQ_nuevo = Q_actual + α * delta")
print(f"Q_nuevo = {Q_actual} + {alpha} * {delta}")
print(f"Q_nuevo = {Q_nuevo}")

# Aplicar actualización
Q_table[estado_actual][accion] = Q_nuevo

print("\n--- Q-Table DESPUÉS de actualización ---")
for i, fila in enumerate(Q_table):
    print(f"Estado {i}: {fila}")

print(f"\n✅ El valor Q({estado_actual},{accion}) cambió de {Q_actual} a {Q_nuevo:.2f}")
print(f"Esto representa un incremento de {Q_nuevo - Q_actual:.2f}")


# ===========================================
# PRUEBA 2B: Política Epsilon-Greedy
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 2B: Política Epsilon-Greedy")
print("="*60)

# --- DATOS ---
Q_valores_estado = [0.2, 0.8, 0.3, 0.5]
epsilon = 0.2
n_simulaciones = 10

# --- FUNCIONES ---
def seleccionar_accion_epsilon_greedy(Q_valores, epsilon):
    """
    Selecciona acción usando política epsilon-greedy
    - Con probabilidad epsilon: acción aleatoria (exploración)
    - Con probabilidad 1-epsilon: mejor acción (explotación)
    """
    if random.random() < epsilon:
        # EXPLORACIÓN: acción aleatoria
        accion = random.randint(0, len(Q_valores) - 1)
        tipo = "EXPLORACIÓN"
    else:
        # EXPLOTACIÓN: mejor acción
        accion = Q_valores.index(max(Q_valores))
        tipo = "EXPLOTACIÓN"
    
    return accion, tipo

# --- LÓGICA ---
print(f"\nQ-valores del estado: {Q_valores_estado}")
print(f"Mejor acción (greedy): {Q_valores_estado.index(max(Q_valores_estado))} (valor {max(Q_valores_estado)})")
print(f"Epsilon (ε): {epsilon} ({epsilon*100}% exploración)")

print(f"\nSimulando {n_simulaciones} selecciones:")
print("-" * 50)

random.seed(42)  # Para reproducibilidad
exploraciones = 0
explotaciones = 0
acciones_seleccionadas = []

for i in range(n_simulaciones):
    accion, tipo = seleccionar_accion_epsilon_greedy(Q_valores_estado, epsilon)
    acciones_seleccionadas.append(accion)
    
    if tipo == "EXPLORACIÓN":
        exploraciones += 1
    else:
        explotaciones += 1
    
    print(f"Selección {i+1}: Acción {accion} (Q={Q_valores_estado[accion]}) - {tipo}")

print("-" * 50)
print(f"\nRESULTADO:")
print(f"  Exploraciones: {exploraciones}/{n_simulaciones} ({exploraciones/n_simulaciones*100:.1f}%)")
print(f"  Explotaciones: {explotaciones}/{n_simulaciones} ({explotaciones/n_simulaciones*100:.1f}%)")
print(f"  Teórico esperado: {epsilon*100}% exploración, {(1-epsilon)*100}% explotación")


# ===========================================
# PRUEBA 2C: Retorno Descontado
# ===========================================

print("\n\n" + "="*60)
print("PRUEBA 2C: Retorno Total Descontado")
print("="*60)

# --- DATOS ---
recompensas = [1, 0, 5, 0, 10]
gamma = 0.9

# --- LÓGICA ---
print(f"\nSecuencia de recompensas: {recompensas}")
print(f"Factor de descuento (γ): {gamma}")
print(f"\nFórmula: G = r₀ + γ*r₁ + γ²*r₂ + γ³*r₃ + ...")

print("\nCálculo paso a paso:")
print("-" * 50)

retorno_total = 0
for t, r in enumerate(recompensas):
    descuento = gamma ** t
    valor_descontado = descuento * r
    retorno_total += valor_descontado
    
    print(f"Tiempo t={t}: γ^{t} * r_{t} = {gamma}^{t} * {r} = {descuento:.4f} * {r} = {valor_descontado:.4f}")

print("-" * 50)
print(f"\nRetorno Total Descontado (G): {retorno_total:.4f}")

# Comparar con retorno sin descuento
retorno_sin_descuento = sum(recompensas)
print(f"\nComparación:")
print(f"  Retorno sin descuento (γ=1): {retorno_sin_descuento}")
print(f"  Retorno descontado (γ={gamma}): {retorno_total:.2f}")
print(f"  Diferencia: {retorno_sin_descuento - retorno_total:.2f}")

print(f"\n💡 Interpretación:")
print(f"   Con γ={gamma}, las recompensas futuras valen menos.")
print(f"   Una recompensa dentro de 3 pasos vale solo {gamma**3:.2%} de su valor original.")


# ===========================================
# EJEMPLO ADICIONAL: Episodio Completo
# ===========================================

print("\n\n" + "="*60)
print("EJEMPLO ADICIONAL: Episodio de Q-Learning Completo")
print("="*60)

# --- DATOS ---
# Grid World 3x3 simplificado
# Estados: 0-8, Objetivo: estado 8
# Acciones: 0=arriba, 1=derecha, 2=abajo, 3=izquierda

Q_table_grid = [[0.0] * 4 for _ in range(9)]
episodio = [
    (0, 1, 0, 1),    # (estado, acción, recompensa, siguiente_estado)
    (1, 1, 0, 2),
    (2, 2, 0, 5),
    (5, 2, 10, 8),   # Llegó al objetivo
]
alpha = 0.5
gamma = 0.9

print("\nSimulación de Grid World 3x3:")
print("Estados: 0-8, Objetivo: estado 8")
print("Acciones: 0=arriba, 1=derecha, 2=abajo, 3=izquierda")
print(f"Parámetros: α={alpha}, γ={gamma}")

print(f"\nEpisodio con {len(episodio)} transiciones:")
for i, (s, a, r, s_next) in enumerate(episodio):
    print(f"  Paso {i+1}: Estado {s} --[acción {a}]--> Estado {s_next}, recompensa={r}")

print("\nActualizaciones de Q-Table:")
print("-" * 60)

for paso, (estado, accion, recompensa, sig_estado) in enumerate(episodio):
    Q_actual = Q_table_grid[estado][accion]
    Q_sig_max = max(Q_table_grid[sig_estado])
    
    objetivo = recompensa + gamma * Q_sig_max
    Q_nuevo = Q_actual + alpha * (objetivo - Q_actual)
    
    Q_table_grid[estado][accion] = Q_nuevo
    
    print(f"\nPaso {paso+1}: Q({estado},{accion})")
    print(f"  Q_actual = {Q_actual:.3f}")
    print(f"  Objetivo = {recompensa} + {gamma} * {Q_sig_max:.3f} = {objetivo:.3f}")
    print(f"  Q_nuevo = {Q_actual:.3f} + {alpha} * ({objetivo:.3f} - {Q_actual:.3f}) = {Q_nuevo:.3f}")

print("\n" + "="*60)
print("FIN DE SOLUCIONES GRUPO 2")
print("="*60)
