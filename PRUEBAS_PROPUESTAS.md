# 📝 PRUEBAS PRÁCTICAS PROPUESTAS - BASE DE CONOCIMIENTO

Basado en los informes de los 5 grupos, aquí hay posibles preguntas de examen práctico.

---

## 📊 GRUPO 1: CLUSTERING Y APRENDIZAJE NO SUPERVISADO

### **PRUEBA 1A: K-Means Simplificado**
**Enunciado:**
Dado un conjunto de puntos 2D, implementa K-Means con K=2 clusters sin usar NumPy ni librerías externas (solo Python puro). Ejecuta 3 iteraciones del algoritmo.

**Datos:**
```python
puntos = [
    [2, 3],
    [3, 3],
    [2, 2],
    [8, 7],
    [7, 8],
    [8, 8]
]
centroides_iniciales = [[2, 3], [8, 7]]
```

**Requisitos:**
- Calcular distancia euclidiana manualmente
- Asignar cada punto al centroide más cercano
- Recalcular centroides como promedio de puntos asignados
- Mostrar estado después de cada iteración

---

### **PRUEBA 1B: Distancia entre Clusters**
**Enunciado:**
Calcula la distancia intra-cluster promedio para un cluster dado. No uses NumPy.

**Datos:**
```python
cluster = [
    [1, 2],
    [2, 3],
    [1.5, 2.5],
    [2, 2]
]
```

**Requisitos:**
- Calcular todas las distancias pares de puntos
- Obtener el promedio
- Imprimir resultado con 2 decimales

---

### **PRUEBA 1C: PCA Manual - Normalización**
**Enunciado:**
Implementa la normalización Z-score de un conjunto de datos sin NumPy.

**Datos:**
```python
datos = [
    [10, 20, 30],
    [15, 25, 35],
    [12, 22, 32],
    [18, 28, 38]
]
```

**Fórmula:** `z = (x - media) / desviación_estándar`

**Requisitos:**
- Calcular media de cada columna
- Calcular desviación estándar de cada columna
- Normalizar cada valor
- Mostrar matriz normalizada

---

## 🎮 GRUPO 2: REINFORCEMENT LEARNING

### **PRUEBA 2A: Q-Learning - Actualización de Q-Table**
**Enunciado:**
Dado un estado, acción, recompensa y siguiente estado, actualiza el valor Q usando la fórmula de Q-Learning.

**Datos:**
```python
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
```

**Fórmula:**
```
Q(s,a) = Q(s,a) + α * [r + γ * max(Q(s',a')) - Q(s,a)]
```

**Requisitos:**
- Implementar la actualización Q-Learning
- Mostrar Q_table antes y después
- Explicar qué significa el nuevo valor

---

### **PRUEBA 2B: Política Epsilon-Greedy**
**Enunciado:**
Implementa una función que seleccione una acción siguiendo la política epsilon-greedy.

**Datos:**
```python
Q_valores_estado = [0.2, 0.8, 0.3, 0.5]  # Q-valores para 4 acciones
epsilon = 0.2  # 20% exploración
```

**Requisitos:**
- Con probabilidad epsilon, elegir acción aleatoria
- Con probabilidad (1-epsilon), elegir mejor acción
- Simular 10 selecciones y contar exploraciones vs explotaciones
- No usar NumPy para la selección aleatoria (usa `random`)

---

### **PRUEBA 2C: Recompensa Acumulada Descontada**
**Enunciado:**
Calcula el retorno total descontado de una secuencia de recompensas.

**Datos:**
```python
recompensas = [1, 0, 5, 0, 10]  # Secuencia de recompensas
gamma = 0.9  # Factor de descuento
```

**Fórmula:**
```
G = r₀ + γ*r₁ + γ²*r₂ + γ³*r₃ + ...
```

**Requisitos:**
- Calcular retorno descontado
- Mostrar cálculo paso a paso
- Explicar el efecto del factor gamma

---

## 🧠 GRUPO 3: REDES NEURONALES ARTIFICIALES (PERCEPTRÓN)

### **PRUEBA 3A: Perceptrón Simple - Clasificación**
**Enunciado:**
Implementa un perceptrón simple que clasifique si un estudiante aprobará basándose en horas de estudio y asistencia.

**Datos:**
```python
estudiantes = [
    [6, 85],   # [horas_estudio, % asistencia]
    [2, 60],
    [8, 95],
    [3, 70],
    [7, 90]
]
pesos = [0.4, 0.3]
bias = -25.0
```

**Requisitos:**
- Calcular suma ponderada para cada estudiante
- Aplicar función de activación escalón (threshold = 0)
- Clasificar como Aprobado (1) o Reprobado (0)
- Mostrar resultados

---

### **PRUEBA 3B: Función de Activación Sigmoide**
**Enunciado:**
Implementa la función sigmoide y calcula su salida para varios valores.

**Fórmula:**
```
σ(x) = 1 / (1 + e^(-x))
```

**Datos:**
```python
valores = [-2, -1, 0, 1, 2, 5]
```

**Requisitos:**
- Implementar función sigmoide usando `math.exp()`
- Calcular salida para cada valor
- Explicar qué rango de salida tiene (0 a 1)

---

### **PRUEBA 3C: Perceptrón Multi-Entrada**
**Enunciado:**
Un perceptrón tiene 4 entradas. Calcula la salida y determina la clasificación.

**Datos:**
```python
entrada = [0.5, 0.8, 0.3, 0.9]
pesos = [0.2, 0.5, -0.3, 0.4]
bias = -0.5
```

**Requisitos:**
- Calcular producto punto manualmente (sin NumPy)
- Agregar bias
- Aplicar función escalón
- Mostrar proceso completo

---

## 👁️ GRUPO 4: REDES NEURONALES CONVOLUCIONALES (CNN)

### **PRUEBA 4A: Convolución 2D Manual**
**Enunciado:**
Aplica una operación de convolución 2D manualmente (sin librerías).

**Datos:**
```python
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
```

**Requisitos:**
- Aplicar kernel sobre la imagen (sin padding)
- Calcular cada posición válida
- Mostrar matriz resultante
- Explicar qué detecta este kernel

---

### **PRUEBA 4B: Max Pooling 2x2**
**Enunciado:**
Aplica max pooling con ventana 2x2 y stride 2.

**Datos:**
```python
feature_map = [
    [1, 3, 2, 4],
    [5, 6, 1, 2],
    [7, 2, 8, 3],
    [1, 4, 5, 9]
]
```

**Requisitos:**
- Dividir en ventanas 2x2
- Obtener máximo de cada ventana
- Mostrar feature map reducido
- Explicar propósito del max pooling

---

### **PRUEBA 4C: Función ReLU**
**Enunciado:**
Implementa la función de activación ReLU y aplícala a una matriz.

**Fórmula:**
```
ReLU(x) = max(0, x)
```

**Datos:**
```python
valores = [
    [-2, 3, -1, 5],
    [0, -4, 2, 1],
    [-3, 7, 0, -5]
]
```

**Requisitos:**
- Aplicar ReLU elemento por elemento
- Mostrar matriz resultante
- Explicar por qué se usa ReLU en CNNs

---

## 🔄 GRUPO 5: REDES NEURONALES RECURRENTES (RNN)

### **PRUEBA 5A: Cálculo de Estado Oculto en RNN**
**Enunciado:**
Calcula el estado oculto en un paso de tiempo de una RNN simple.

**Fórmula:**
```
h_t = tanh(W_hh * h_{t-1} + W_xh * x_t + b_h)
```

**Datos:**
```python
h_anterior = [0.5, 0.3]  # Estado oculto anterior
x_actual = [1.0, 0.8]    # Entrada actual

W_hh = [
    [0.2, 0.1],
    [0.3, 0.4]
]
W_xh = [
    [0.5, 0.2],
    [0.1, 0.6]
]
bias = [0.1, 0.2]
```

**Requisitos:**
- Multiplicación de matrices manualmente
- Aplicar función tanh: `tanh(x) = (e^x - e^-x)/(e^x + e^-x)`
- Calcular nuevo estado oculto
- Mostrar proceso paso a paso

---

### **PRUEBA 5B: Secuencia en RNN (3 pasos)**
**Enunciado:**
Procesa una secuencia de 3 entradas a través de una RNN simple.

**Datos:**
```python
secuencia = [[1], [0], [1]]  # 3 pasos de tiempo
W_hh = [[0.5]]
W_xh = [[0.8]]
bias = [0.0]
h_0 = [0.0]  # Estado inicial
```

**Requisitos:**
- Procesar cada paso de tiempo secuencialmente
- Actualizar estado oculto en cada paso
- Usar función sigmoide como activación
- Mostrar h_1, h_2, h_3

---

### **PRUEBA 5C: Análisis de Sentimiento Simplificado**
**Enunciado:**
Implementa un clasificador de sentimiento básico usando puntajes de palabras.

**Datos:**
```python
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
```

**Requisitos:**
- Tokenizar cada texto (dividir en palabras)
- Sumar puntajes de palabras conocidas
- Clasificar: positivo (>0.5), negativo (<-0.5), neutral (resto)
- Mostrar clasificación de cada texto

---

## 🎯 PRUEBA INTEGRADORA (NIVEL AVANZADO)

### **PRUEBA INTEGRAL: Mini Red Neuronal (2 capas)**
**Enunciado:**
Implementa una red neuronal simple con:
- 2 neuronas de entrada
- 2 neuronas en capa oculta
- 1 neurona de salida

**Datos:**
```python
entrada = [0.5, 0.8]

# Pesos capa oculta (2 neuronas, 2 entradas cada una)
W1 = [
    [0.2, 0.5],  # Pesos neurona oculta 1
    [0.3, 0.4]   # Pesos neurona oculta 2
]
b1 = [0.1, 0.2]  # Bias capa oculta

# Pesos capa salida (1 neurona, 2 entradas)
W2 = [[0.6, 0.7]]
b2 = [0.3]
```

**Requisitos:**
1. Forward pass completo:
   - Calcular salidas capa oculta (usar sigmoide)
   - Calcular salida final (usar sigmoide)
2. Mostrar valores intermedios
3. Clasificar salida (>0.5 = clase 1, <=0.5 = clase 0)

---

## 📚 FORMATOS DE RESPUESTA ESPERADOS

Para cada prueba debes:

1. **Código Python limpio y comentado**
2. **Sin usar NumPy, Pandas, TensorFlow, PyTorch**
3. **Solo librerías estándar**: `math`, `random`
4. **Mostrar cálculos intermedios**
5. **Explicar resultados con print statements**

### Ejemplo de Formato:
```python
# --- DATOS ---
# [declarar variables]

# --- FUNCIONES AUXILIARES ---
# [funciones necesarias]

# --- LÓGICA PRINCIPAL ---
# [implementación paso a paso con prints]

# --- RESULTADOS ---
# [mostrar conclusiones]
```

---

## ⏱️ TIEMPO ESTIMADO POR PRUEBA

- Pruebas Básicas (1A-1C, 2A-2C, 3A-3C, 4A-4C, 5A-5C): **15-20 minutos c/u**
- Prueba Integradora: **30-40 minutos**

---

## 💡 CONSEJOS

1. Lee bien el enunciado y datos antes de programar
2. Comienza con pseudocódigo si estás atascado
3. Verifica dimensiones de matrices antes de multiplicar
4. Usa prints para debug y mostrar proceso
5. Revisa fórmulas matemáticas cuidadosamente
6. Prueba con casos simples primero

---

## 📝 CRITERIOS DE EVALUACIÓN

- **Correctitud del algoritmo** (40%)
- **Uso de Python puro sin librerías prohibidas** (20%)
- **Claridad del código y comentarios** (20%)
- **Mostrar proceso y resultados intermedios** (10%)
- **Interpretación de resultados** (10%)

---

**¡Buena suerte en tu preparación! 🚀**
