import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Minería de Datos - Metodología KDD")
st.write("Análisis de la Base de Datos de Estudiantes")

# =========================================================================
# FASE 1: SELECCIÓN DE DATOS (Data Selection)
# =========================================================================
st.header("1. Selección de Datos")
st.write("Identificamos y cargamos la fuente de datos (archivo Excel enviado por la docente).")

archivo_excel = "EC.5. ESTUDIANTES-0105975569-20260421083556.xls"

try:
    # Cargamos el dataset objetivo
    df_raw = pd.read_excel(archivo_excel)
    st.write("**Dataset Objetivo Seleccionado (Primeros 5 registros):**")
    st.dataframe(df_raw.head())
except Exception as e:
    st.error(f"No se pudo encontrar o leer el archivo. Asegúrate de que el nombre sea idéntico: {e}")

# =========================================================================
# FASE 2: PREPROCESAMIENTO / LIMPIEZA (Data Cleaning / Preprocessing)
# =========================================================================
st.header("2. Preprocesamiento y Limpieza")
st.write("En esta etapa eliminamos ruidos, datos nulos o corregimos formatos.")

# Operación de limpieza: Eliminamos filas completamente vacías si existieran
df_cleaned = df_raw.dropna(how='all')
st.write(f"Dimensiones originales: {df_raw.shape} | Dimensiones tras limpieza básica: {df_cleaned.shape}")
st.success("Datos preprocesados correctamente.")

# =========================================================================
# FASE 3: TRANSFORMACIÓN (Data Transformation)
# =========================================================================
st.header("3. Transformación de Datos")
st.write("Reducimos o transformamos las variables para prepararlas para los algoritmos.")

# Guardamos la lista de columnas disponibles
columnas_disponibles = list(df_cleaned.columns)
st.write("**Variables consolidadas disponibles para minar:**")
st.write(columnas_disponibles)

# =========================================================================
# FASE 4: MINERÍA DE DATOS (Data Mining)
# =========================================================================
st.header("4. Minería de Datos")
st.write("Aplicamos técnicas analíticas o estadísticas para descubrir patrones descriptivos.")

# Definimos las columnas reales que encontramos en la Fase 3
col_carrera = "nombre_carrera"
col_sexo = "sexo"

if col_carrera in df_cleaned.columns and col_sexo in df_cleaned.columns:
    # Patrón 1: Conteo por Carreras
    patron_carrera = df_cleaned[col_carrera].value_counts()
    st.write("### 📊 Patrón Descubierto: Distribución por Carreras")
    st.dataframe(patron_carrera)
    
    # Patrón 2: Conteo por Sexo
    patron_sexo = df_cleaned[col_sexo].value_counts()
    st.write("### 👥 Patrón Descubierto: Distribución por Sexo")
    st.dataframe(patron_sexo)

    # =========================================================================
    # FASE 5: INTERPRETACIÓN Y EVALUACIÓN (Interpretation / Evaluation)
    # =========================================================================
    st.header("5. Interpretación y Evaluación")
    st.write("Visualizamos los patrones estadísticos para transformarlos en conocimiento estratégico.")
    
    # Gráfica 1: Alumnos por Carrera
    st.write("#### Gráfica de Barras: Cantidad de Estudiantes por Carrera")
    fig1, ax1 = plt.subplots(figsize=(10, 5))
    patron_carrera.plot(kind='bar', ax=ax1, color='teal')
    ax1.set_title("Estudiantes matriculados por Carrera")
    ax1.set_ylabel("Cantidad de Alumnos")
    ax1.set_xlabel("Carreras")
    plt.xticks(rotation=45, ha='right') # Inclina los nombres para que no se amontonen
    st.pyplot(fig1)
    
    # Gráfica 2: Alumnos por Sexo
    st.write("#### Gráfica de Barras: Distribución de Género")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    patron_sexo.plot(kind='bar', ax=ax2, color='orange')
    ax2.set_title("Distribución por Sexo")
    ax2.set_ylabel("Cantidad")
    ax2.set_xlabel("Sexo")
    st.pyplot(fig2)
    
    st.success("¡Análisis KDD completado con éxito para la base de datos real!")
else:
    st.error("No se encontraron las columnas especificadas en el archivo de datos.")