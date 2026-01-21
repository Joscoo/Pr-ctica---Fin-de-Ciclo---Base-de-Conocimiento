"""
===========================================
FUNDAMENTOS DE PYTHON
===========================================
Este archivo cubre los conceptos básicos de Python
"""

# ===========================================
# 1. VARIABLES Y TIPOS DE DATOS
# ===========================================
print("=== VARIABLES Y TIPOS DE DATOS ===\n")

# Variables - no necesitan declaración de tipo
nombre = "Juan"              # String (cadena de texto)
edad = 25                    # Integer (entero)
altura = 1.75               # Float (decimal)
es_estudiante = True        # Boolean (booleano)

print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"Altura: {altura}")
print(f"Es estudiante: {es_estudiante}")
print(f"Tipo de variable 'nombre': {type(nombre)}\n")


# ===========================================
# 2. ENTRADA Y SALIDA DE DATOS
# ===========================================
print("=== ENTRADA Y SALIDA DE DATOS ===\n")

# Salida de datos con print()
print("Hola, este es un mensaje simple")
print("Puedes imprimir", "múltiples", "valores", "separados por comas")

# Entrada de datos con input()
# Descomentar las siguientes líneas para probar entrada de usuario:
# nombre_usuario = input("¿Cuál es tu nombre? ")
# print(f"¡Hola {nombre_usuario}!")

# Convertir entrada a número
# edad_usuario = int(input("¿Cuántos años tienes? "))
# print(f"Tienes {edad_usuario} años")

# Ejemplo sin input interactivo:
nombre_usuario = "María"
edad_usuario = 30
print(f"¡Hola {nombre_usuario}!")
print(f"Tienes {edad_usuario} años\n")


# ===========================================
# 3. LISTAS (ARRAYS)
# ===========================================
print("=== LISTAS ===\n")

# Crear una lista
frutas = ["manzana", "banana", "naranja", "uva"]
print(f"Lista de frutas: {frutas}")

# Acceder a elementos (índice empieza en 0)
print(f"Primera fruta: {frutas[0]}")
print(f"Última fruta: {frutas[-1]}")

# Agregar elementos
frutas.append("pera")
print(f"Después de agregar pera: {frutas}")

# Insertar en posición específica
frutas.insert(1, "kiwi")
print(f"Después de insertar kiwi en posición 1: {frutas}")

# Eliminar elementos
frutas.remove("banana")
print(f"Después de eliminar banana: {frutas}")

# Longitud de la lista
print(f"Número de frutas: {len(frutas)}")

# Listas de números
numeros = [1, 2, 3, 4, 5]
print(f"\nLista de números: {numeros}")

# Operaciones con listas
numeros.append(6)
print(f"Agregar 6: {numeros}")
numeros.pop()  # Elimina el último elemento
print(f"Eliminar último: {numeros}")
print()


# ===========================================
# 4. RECORRIDOS CON FOR
# ===========================================
print("=== RECORRIDOS CON FOR ===\n")

# Recorrer una lista
print("Recorriendo lista de frutas:")
for fruta in frutas:
    print(f"  - {fruta}")

print("\nRecorriendo lista de números:")
for numero in numeros:
    print(f"  Número: {numero}")

# Usar range() para generar secuencias
print("\nUsando range(5):")
for i in range(5):
    print(f"  i = {i}")

print("\nUsando range(1, 6):")
for i in range(1, 6):
    print(f"  i = {i}")

print("\nUsando range con paso (0 a 10 de 2 en 2):")
for i in range(0, 11, 2):
    print(f"  i = {i}")

# Recorrer con índice
print("\nRecorrer con índice usando enumerate:")
for indice, fruta in enumerate(frutas):
    print(f"  Posición {indice}: {fruta}")

# Recorrer con índice usando range y len
print("\nRecorrer con índice usando range y len:")
for i in range(len(frutas)):
    print(f"  frutas[{i}] = {frutas[i]}")
print()


# ===========================================
# 5. LISTAS POR COMPRENSIÓN
# ===========================================
print("=== LISTAS POR COMPRENSIÓN ===\n")

# Crear lista de cuadrados
cuadrados = [x**2 for x in range(1, 6)]
print(f"Cuadrados de 1 a 5: {cuadrados}")

# Filtrar lista
numeros_todos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = [n for n in numeros_todos if n % 2 == 0]
print(f"Números pares: {pares}")

# Transformar elementos
frutas_mayusculas = [f.upper() for f in frutas]
print(f"Frutas en mayúsculas: {frutas_mayusculas}\n")


# ===========================================
# 6. OPERACIONES COMUNES CON LISTAS
# ===========================================
print("=== OPERACIONES COMUNES ===\n")

valores = [5, 2, 8, 1, 9, 3]
print(f"Lista original: {valores}")
print(f"Máximo: {max(valores)}")
print(f"Mínimo: {min(valores)}")
print(f"Suma: {sum(valores)}")

# Ordenar
valores_ordenados = sorted(valores)
print(f"Lista ordenada: {valores_ordenados}")

# Ordenar en reversa
valores.sort(reverse=True)
print(f"Lista ordenada descendente: {valores}")

# Copiar una lista
copia_valores = valores.copy()
print(f"Copia de la lista: {copia_valores}\n")


# ===========================================
# 7. LISTAS ANIDADAS (MATRICES)
# ===========================================
print("=== LISTAS ANIDADAS (MATRICES) ===\n")

# Crear una matriz 3x3
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matriz 3x3:")
for fila in matriz:
    print(f"  {fila}")

# Acceder a elementos
print(f"\nElemento en posición [0][0]: {matriz[0][0]}")
print(f"Elemento en posición [1][2]: {matriz[1][2]}")

# Recorrer matriz con índices
print("\nRecorrer matriz con índices:")
for i in range(len(matriz)):
    for j in range(len(matriz[i])):
        print(f"  matriz[{i}][{j}] = {matriz[i][j]}")
print()


# ===========================================
# 8. FUNCIONES BÁSICAS
# ===========================================
print("=== FUNCIONES ===\n")

def saludar(nombre):
    """Función simple que saluda"""
    return f"¡Hola {nombre}!"

def sumar(a, b):
    """Función que suma dos números"""
    return a + b

def calcular_promedio(lista_numeros):
    """Calcula el promedio de una lista"""
    if len(lista_numeros) == 0:
        return 0
    return sum(lista_numeros) / len(lista_numeros)

# Usar las funciones
print(saludar("Carlos"))
print(f"5 + 3 = {sumar(5, 3)}")

notas = [85, 90, 78, 92, 88]
print(f"Notas: {notas}")
print(f"Promedio: {calcular_promedio(notas):.2f}\n")


# ===========================================
# 9. CONDICIONALES
# ===========================================
print("=== CONDICIONALES ===\n")

edad_persona = 18

if edad_persona >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")

# if-elif-else
calificacion = 85

if calificacion >= 90:
    print("Excelente")
elif calificacion >= 80:
    print("Muy bien")
elif calificacion >= 70:
    print("Bien")
else:
    print("Necesitas mejorar")
print()


# ===========================================
# 10. WHILE LOOP
# ===========================================
print("=== WHILE LOOP ===\n")

contador = 0
print("Contando hasta 5:")
while contador < 5:
    print(f"  Contador: {contador}")
    contador += 1
print()


print("===========================================")
print("FIN DEL TUTORIAL DE FUNDAMENTOS")
print("===========================================")
