import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Metodologías para el Proceso de Minería de Datos")
st.write("PRACTICA 1")

# 1. Primero defines los datos del diccionario
data = {
    'Producto': ['Laptop', 'Smartphone', 'Tablet', 'Monitor', 'Teclado'],
    'Precio': [1000, 500, 300, 200, 50],
    'Cantidad': [10, 20, 15, 5, 30]
}

# 2. Luego creas el DataFrame con esos datos
df = pd.DataFrame(data)

# 3. Y al final de todo, lo muestras en la web
st.dataframe(df)

st.write("Graficas")

# --- GRÁFICA 1: PRECIOS ---
st.header("Grafica de precio de los productos")
fig1, ax1 = plt.subplots()  # Usamos fig1 y ax1 para no mezclar con la otra gráfica
ax1.bar(df['Producto'], df['Precio'], color='blue')
ax1.set_xlabel('Producto')
ax1.set_ylabel('Precio')
ax1.set_title('Precio de los productos')
st.pyplot(fig1)

# --- GRÁFICA 2: CANTIDAD (STOCK) ---
st.header("Grafica de cantidad de los productos")
fig2, ax2 = plt.subplots()  # Usamos fig2 y ax2 para que sea un lienzo nuevo
ax2.bar(df['Producto'], df['Cantidad'], color='orange') # Cambiado 'Stock' por 'Cantidad'
ax2.set_xlabel('Producto')   
ax2.set_ylabel('Cantidad')
ax2.set_title('Cantidad de los productos en stock')
st.pyplot(fig2)

