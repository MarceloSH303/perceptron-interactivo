# Importar las bibliotecas necesarias para la interfaz y las gráficas
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# Título principal de la aplicación
st.title("Perceptrón Interactivo")

# Selección de la compuerta lógica
compuerta = st.selectbox("Selecciona una compuerta lógica", ["AND", "OR", "XOR"])

# Definimos los patrones según la compuerta lógica seleccionada
if compuerta == "AND":
    patrones = [
        ([0, 0], 0),
        ([0, 1], 0),
        ([1, 0], 0),
        ([1, 1], 1)
    ]
elif compuerta == "OR":
    patrones = [
        ([0, 0], 0),
        ([0, 1], 1),
        ([1, 0], 1),
        ([1, 1], 1)
    ]
elif compuerta == "XOR":
    patrones = [
        ([0, 0], 0),
        ([0, 1], 1),
        ([1, 0], 1),
        ([1, 1], 0)
    ]

# Creamos dos columnas para organizar los controles y la visualización
col1, col2 = st.columns(2)

# Columna 1 Controles
with col1:

    st.header("Controles del Perceptrón")

    # Controles interactivos para ajustar los pesos y el sesgo manualmente
    w1 = st.slider("Peso 1 (w1)", -10.0, 10.0, 0.0) 
    w2 = st.slider("Peso 2 (w2)", -10.0, 10.0, 0.0)
    b = st.slider("Sesgo (b)", -10.0, 10.0, 0.0)

    # Entradas binarias del perceptrón
    x1 = st.selectbox("Entrada 1 (x1)", [0, 1])
    x2 = st.selectbox("Entrada 2 (x2)", [0, 1])

    # Calculamos la suma ponderada del perceptrón
    z = (w1 * x1) + (w2 * x2) + b

    # Aplicamos la función de activación escalón
    if z >= 0:
        salida = 1
    else:
        salida = 0
    
    # Evaluamos el desempeño del perceptrón con los patrones definidos
    correctos = 0

    # Evaluamos todos los patrones
    for entradas, esperado in patrones:

        x1_patron = entradas[0]
        x2_patron = entradas[1]
        
        z_patron = (w1 * x1_patron) + (w2 * x2_patron) + b
        
        if z_patron >= 0:
            salida_patron = 1
        else:
            salida_patron = 0
        
        # Verificamos la clasificación correcta del patrón
        if salida_patron == esperado:
            correctos += 1 
    
    # Mostramos los resultados
    st.write("Valor de z:", z)
    st.write("Salida del Perceptrón:", salida)
    st.write("Patrones clasificados correctamente:", correctos, "/ 4")

# Columna 2: Visualización gráfica
with col2:

    st.header("Visualización de la Frontera de Decisión")
    
    # Creamos el plano cartesiano para visualizar la frontera de decisión
    fig, ax = plt.subplots()
    
    # Generamos múltiples valores en x para dibujar la frontera
    x = np.linspace(-10, 10, 400)
    
    # Evitamos la división por cero
    if w2 != 0:
        y = -(w1 * x + b) / w2
    
        # Graficamos la línea de decisión
        ax.plot(x, y, color="black", linewidth=2) 
    
    # Representamos las combinaciones binarias en el plano
    ax.scatter([0, 0, 1, 1], [0, 1, 0, 1], color="red", s=100) 

    # Configuramos los límites del gráfico para una mejor visualización
    ax.set_xlim(-1, 2)
    ax.set_ylim(-1, 2)
    
    # Configuración visual del plano cartesiano
    ax.set_xlabel("Entrada x1")
    ax.set_ylabel("Entrada x2")
    ax.set_title("Línea de Decisión del Perceptrón")
    ax.grid(True)

    # Mostramos el gráfico en la aplicación
    st.pyplot(fig)

