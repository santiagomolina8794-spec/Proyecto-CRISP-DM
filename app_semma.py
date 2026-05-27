import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Minería de Datos - Metodología SEMMA")
st.write("Análisis descriptivo de la Base de Datos de Estudiantes")

# Cargamos la base de datos real
archivo_excel = "EC.5. ESTUDIANTES-0105975569-20260421083556.xls"

try:
    df_raw = pd.read_excel(archivo_excel)
    df_cleaned = df_raw.dropna(how='all')
except Exception as e:
    st.error(f"Error al cargar el archivo: {e}")
    st.stop()

# =========================================================================
# 1. SAMPLE (Muestreo)
# =========================================================================
st.header("1. Sample (Muestreo)")
st.write("Seleccionamos un subconjunto de datos representativo. Útil para trabajar de forma ágil con grandes volúmenes.")

# Slider interactivo para simular el muestreo estadístico
porcentaje = st.slider("Selecciona el % de la muestra para el análisis:", 10, 100, 50)
df_sample = df_cleaned.sample(frac=(porcentaje/100), random_state=42)

st.write(f"**Dataset completo:** {df_cleaned.shape[0]} registros | **Muestra activa ({porcentaje}%):** {df_sample.shape[0]} registros.")

# =========================================================================
# 2. EXPLORE (Exploración)
# =========================================================================
st.header("2. Explore (Exploración)")
st.write("Buscamos tendencias latentes, distribuciones y relaciones iniciales en la muestra.")

col_colegio = "tipo_colegio"
col_etnia = "etnia"

col1, col2 = st.columns(2)
with col1:
    if col_colegio in df_sample.columns:
        st.write("**Distribución por Tipo de Colegio:**")
        st.dataframe(df_sample[col_colegio].value_counts())
with col2:
    if col_etnia in df_sample.columns:
        st.write("**Distribución por Etnia:**")
        st.dataframe(df_sample[col_etnia].value_counts())

# =========================================================================
# 3. MODIFY (Modificación)
# =========================================================================
st.header("3. Modify (Modificación)")
st.write("Etapa donde se crean, transforman o seleccionan variables para el modelo.")

col_provincia = "provincia_residencia"
if col_provincia in df_sample.columns:
    st.info(f"Variable '{col_provincia}' seleccionada y formateada para el análisis de procedencia geográfica.")
    patron_provincia = df_sample[col_provincia].value_counts()

# =========================================================================
# 4. MODEL (Modelado)
# =========================================================================
st.header("4. Model (Modelado)")
st.write("Aplicamos técnicas de estructuración. En minería descriptiva, los modelos se representan con frecuencias consolidadas.")

if col_colegio in df_sample.columns:
    st.write("#### Modelo Gráfico: Procedencia Académica (Colegios)")
    fig, ax = plt.subplots(figsize=(7, 3.5))
    df_sample[col_colegio].value_counts().plot(kind='bar', ax=ax, color='orange')
    ax.set_title("Modelo de Frecuencias: Tipo de Colegio")
    ax.set_ylabel("Cantidad de Estudiantes")
    ax.set_xlabel("Tipo")
    st.pyplot(fig)

# =========================================================================
# 5. ASSESS (Evaluación)
# =========================================================================
st.header("5. Assess (Evaluación)")
st.write("Evaluamos la utilidad de los hallazgos y si la muestra representa bien la realidad para la toma de decisiones.")

st.success("¡Flujo SEMMA ejecutado con éxito! Los patrones visuales reflejan con precisión el comportamiento de la muestra seleccionada.")