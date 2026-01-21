import math

# --- DATOS ---
estudiantes = [
    [8, 9, 10], 
    [5, 4, 6],   
    [9, 9, 4]    
]
pesos = [0.3, 0.5, 0.2]
bias = -6.0 

# --- LÓGICA ---
def funcion_escalon(z):
    # Lógica de decisión simple (Grupo 3)
    if z >= 0:
        return 1 # Aprobado
    else:
        return 0 # Reprobado

print("--- RESULTADOS DEL PERCEPTRÓN ---")

for i, estudiante in enumerate(estudiantes):
    # 1. CALCULO DE LA SUMA PONDERADA 
    # se multiplica pos[0] con pos[0], pos[1] con pos[1]... según la fórmula
    suma_ponderada = 0
    
    # Usamos zip para iterar dos listas a la vez (notas y pesos)
    # Si no saben usar zip, pueden usar un for j in range(len(pesos))
    for nota, peso in zip(estudiante, pesos):
        suma_ponderada += nota * peso
    
    # 2. AGREGAR EL BIAS
    z = suma_ponderada + bias
    
    # 3. ACTIVACIÓN
    resultado = funcion_escalon(z)
    
    estado = "APROBADO" if resultado == 1 else "REPROBADO"
    print(f"Estudiante {i+1} (Score: {z:.2f}): {estado}")