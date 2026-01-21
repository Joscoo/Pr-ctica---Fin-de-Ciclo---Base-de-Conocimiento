"""
Script para analizar PDFs de informes y exámenes
Extrae y analiza el contenido de los archivos PDF
"""

import PyPDF2
import re
from collections import defaultdict

def extraer_texto_pdf(ruta_pdf):
    """Extrae todo el texto de un archivo PDF"""
    texto_completo = []
    try:
        with open(ruta_pdf, 'rb') as archivo:
            lector_pdf = PyPDF2.PdfReader(archivo)
            num_paginas = len(lector_pdf.pages)
            print(f"\n📄 Procesando: {ruta_pdf}")
            print(f"   Total de páginas: {num_paginas}")
            
            for i, pagina in enumerate(lector_pdf.pages, 1):
                texto = pagina.extract_text()
                if texto:
                    texto_completo.append(f"\n{'='*80}\nPÁGINA {i}\n{'='*80}\n{texto}")
            
            return '\n'.join(texto_completo), num_paginas
    except Exception as e:
        print(f"❌ Error al leer {ruta_pdf}: {str(e)}")
        return None, 0

def identificar_temas(texto):
    """Identifica temas principales en el texto"""
    temas_encontrados = []
    
    # Patrones comunes de temas en documentos académicos
    patrones_temas = [
        r'(?:TEMA|Tema|UNIDAD|Unidad|CAPÍTULO|Capítulo)\s*\d*[:\-]?\s*([^\n]+)',
        r'(?:^|\n)([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ\s]{10,})\s*(?:\n|$)',  # Títulos en mayúsculas
        r'(?:^|\n)(\d+\.\s*[A-Z][^\n]{10,})',  # Numerados como "1. Título"
    ]
    
    for patron in patrones_temas:
        matches = re.findall(patron, texto, re.MULTILINE)
        temas_encontrados.extend(matches)
    
    return temas_encontrados

def identificar_conceptos_clave(texto):
    """Identifica conceptos clave y términos técnicos"""
    # Palabras clave técnicas comunes en IA/ML/Programación
    conceptos_tecnicos = {
        'Machine Learning': ['machine learning', 'aprendizaje automático', 'ml'],
        'Redes Neuronales': ['red neuronal', 'redes neuronales', 'neural network', 'perceptrón', 'backpropagation'],
        'Deep Learning': ['deep learning', 'aprendizaje profundo'],
        'Clustering': ['clustering', 'agrupamiento', 'k-means', 'kmeans', 'dbscan', 'hierarchical'],
        'Clasificación': ['clasificación', 'clasificador', 'classification', 'knn', 'svm', 'decision tree'],
        'Regresión': ['regresión', 'regression', 'lineal', 'logística'],
        'NLP': ['nlp', 'procesamiento de lenguaje natural', 'natural language processing', 'tokenización', 'stemming'],
        'Computer Vision': ['visión artificial', 'computer vision', 'imagen', 'cnn', 'convolucional'],
        'Optimización': ['optimización', 'gradiente', 'adam', 'sgd'],
        'Estadística': ['estadística', 'probabilidad', 'distribución', 'correlación'],
        'Python': ['python', 'numpy', 'pandas', 'scikit-learn', 'tensorflow', 'keras', 'matplotlib'],
        'Datos': ['dataset', 'datos', 'entrenamiento', 'validación', 'testing', 'features', 'características'],
        'Métricas': ['accuracy', 'precisión', 'recall', 'f1-score', 'métricas', 'evaluación'],
    }
    
    texto_lower = texto.lower()
    conceptos_encontrados = defaultdict(list)
    
    for categoria, terminos in conceptos_tecnicos.items():
        for termino in terminos:
            if termino in texto_lower:
                # Encontrar contexto alrededor del término
                patron = re.compile(r'.{0,50}' + re.escape(termino) + r'.{0,50}', re.IGNORECASE)
                matches = patron.findall(texto)
                if matches:
                    conceptos_encontrados[categoria].append(termino)
    
    return dict(conceptos_encontrados)

def identificar_algoritmos(texto):
    """Identifica algoritmos y técnicas mencionados"""
    algoritmos = [
        'K-Means', 'KNN', 'SVM', 'Random Forest', 'Decision Tree',
        'Naive Bayes', 'Logistic Regression', 'Linear Regression',
        'Neural Network', 'CNN', 'RNN', 'LSTM', 'GAN',
        'PCA', 'LDA', 'Gradient Descent', 'Backpropagation',
        'DBSCAN', 'Hierarchical Clustering', 'Apriori',
        'AdaBoost', 'XGBoost', 'Perceptron'
    ]
    
    texto_lower = texto.lower()
    algoritmos_encontrados = []
    
    for algoritmo in algoritmos:
        if algoritmo.lower() in texto_lower:
            algoritmos_encontrados.append(algoritmo)
    
    return algoritmos_encontrados

def buscar_ejercicios(texto):
    """Busca indicadores de ejercicios o ejemplos prácticos"""
    patrones_ejercicios = [
        r'(?:ejercicio|ejemplo|práctica|problema|actividad)\s*\d*[:\-]?\s*([^\n]{20,})',
        r'(?:^|\n)(\d+\.\s*(?:Realizar|Implementar|Crear|Desarrollar|Escribir)[^\n]{20,})',
    ]
    
    ejercicios = []
    for patron in patrones_ejercicios:
        matches = re.findall(patron, texto, re.IGNORECASE | re.MULTILINE)
        ejercicios.extend(matches)
    
    return ejercicios

def analizar_estructura_examen(texto):
    """Analiza la estructura de un examen"""
    estructura = {
        'num_preguntas': 0,
        'tipos_preguntas': [],
        'puntuacion': [],
        'secciones': []
    }
    
    # Buscar preguntas numeradas
    preguntas = re.findall(r'(?:^|\n)(\d+[\.\)]\s*[^\n]+)', texto, re.MULTILINE)
    estructura['num_preguntas'] = len(preguntas)
    
    # Buscar tipos de preguntas
    if re.search(r'verdadero|falso|v/f', texto, re.IGNORECASE):
        estructura['tipos_preguntas'].append('Verdadero/Falso')
    if re.search(r'opción múltiple|multiple choice|seleccione', texto, re.IGNORECASE):
        estructura['tipos_preguntas'].append('Opción Múltiple')
    if re.search(r'complete|completar|llene', texto, re.IGNORECASE):
        estructura['tipos_preguntas'].append('Completar')
    if re.search(r'desarrolle|explique|describa', texto, re.IGNORECASE):
        estructura['tipos_preguntas'].append('Desarrollo')
    if re.search(r'código|programa|implemente|script', texto, re.IGNORECASE):
        estructura['tipos_preguntas'].append('Programación/Código')
    
    # Buscar puntuaciones
    puntos = re.findall(r'(\d+)\s*punto[s]?', texto, re.IGNORECASE)
    if puntos:
        estructura['puntuacion'] = [int(p) for p in puntos]
    
    return estructura

def generar_reporte(archivo_informes, archivo_examen):
    """Genera un reporte completo del análisis"""
    print("\n" + "="*80)
    print("ANÁLISIS DE DOCUMENTOS PDF")
    print("="*80)
    
    # Analizar archivo de informes
    print("\n\n📚 ANALIZANDO ARCHIVO DE INFORMES...")
    texto_informes, num_paginas_informes = extraer_texto_pdf(archivo_informes)
    
    if texto_informes:
        print(f"\n✅ Archivo leído exitosamente ({num_paginas_informes} páginas)")
        
        print("\n" + "-"*80)
        print("1. TEMAS PRINCIPALES IDENTIFICADOS")
        print("-"*80)
        temas = identificar_temas(texto_informes)
        if temas:
            temas_unicos = list(set([t.strip() for t in temas if len(t.strip()) > 5]))[:20]
            for i, tema in enumerate(temas_unicos, 1):
                print(f"   {i}. {tema}")
        else:
            print("   No se identificaron temas con formato estándar")
        
        print("\n" + "-"*80)
        print("2. CONCEPTOS CLAVE POR CATEGORÍA")
        print("-"*80)
        conceptos = identificar_conceptos_clave(texto_informes)
        for categoria, terminos in sorted(conceptos.items()):
            print(f"\n   📌 {categoria}:")
            terminos_unicos = list(set(terminos))
            for termino in terminos_unicos[:10]:
                print(f"      • {termino}")
        
        print("\n" + "-"*80)
        print("3. ALGORITMOS Y TÉCNICAS MENCIONADOS")
        print("-"*80)
        algoritmos = identificar_algoritmos(texto_informes)
        if algoritmos:
            for i, algo in enumerate(sorted(set(algoritmos)), 1):
                print(f"   {i}. {algo}")
        else:
            print("   No se identificaron algoritmos específicos")
        
        print("\n" + "-"*80)
        print("4. EJERCICIOS Y EJEMPLOS PRÁCTICOS")
        print("-"*80)
        ejercicios = buscar_ejercicios(texto_informes)
        if ejercicios:
            for i, ej in enumerate(ejercicios[:10], 1):
                print(f"   {i}. {ej[:100]}...")
        else:
            print("   No se identificaron ejercicios con formato estándar")
        
        # Guardar texto completo para revisión
        with open('contenido_informes.txt', 'w', encoding='utf-8') as f:
            f.write(texto_informes)
        print(f"\n💾 Contenido completo guardado en: contenido_informes.txt")
    
    # Analizar archivo de examen
    print("\n\n" + "="*80)
    print("📝 ANALIZANDO EJEMPLO DE EXAMEN...")
    print("="*80)
    texto_examen, num_paginas_examen = extraer_texto_pdf(archivo_examen)
    
    if texto_examen:
        print(f"\n✅ Archivo leído exitosamente ({num_paginas_examen} páginas)")
        
        print("\n" + "-"*80)
        print("ESTRUCTURA DEL EXAMEN")
        print("-"*80)
        estructura = analizar_estructura_examen(texto_examen)
        
        print(f"\n   📊 Número de preguntas detectadas: {estructura['num_preguntas']}")
        
        if estructura['tipos_preguntas']:
            print(f"\n   📝 Tipos de preguntas encontradas:")
            for tipo in estructura['tipos_preguntas']:
                print(f"      • {tipo}")
        
        if estructura['puntuacion']:
            print(f"\n   💯 Puntuaciones mencionadas: {estructura['puntuacion']}")
            print(f"      Total aproximado: {sum(estructura['puntuacion'])} puntos")
        
        # Temas del examen
        print("\n" + "-"*80)
        print("TEMAS CUBIERTOS EN EL EXAMEN")
        print("-"*80)
        conceptos_examen = identificar_conceptos_clave(texto_examen)
        for categoria, terminos in sorted(conceptos_examen.items()):
            print(f"   • {categoria}")
        
        # Guardar texto completo del examen
        with open('contenido_examen.txt', 'w', encoding='utf-8') as f:
            f.write(texto_examen)
        print(f"\n💾 Contenido completo guardado en: contenido_examen.txt")
    
    print("\n\n" + "="*80)
    print("✅ ANÁLISIS COMPLETADO")
    print("="*80)
    print("\nSe han generado los siguientes archivos:")
    print("   • contenido_informes.txt - Texto completo del PDF de informes")
    print("   • contenido_examen.txt - Texto completo del PDF de examen")
    print("\nRevisa estos archivos para obtener el contenido completo extraído.")

if __name__ == "__main__":
    # Rutas de los archivos
    ruta_informes = r"d:\ESPOCH\7mo Semestre\Base de Conocimiento\Práctica - Fin de Ciclo\Informes_Unido.pdf"
    ruta_examen = r"d:\ESPOCH\7mo Semestre\Base de Conocimiento\Práctica - Fin de Ciclo\Ejemplo de examen práctico\EJEMPLO DE EXAMEN PRÁCTICO_FIN_CICLO.pdf"
    
    generar_reporte(ruta_informes, ruta_examen)
