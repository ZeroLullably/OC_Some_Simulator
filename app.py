
import streamlit as st
import random
import pandas as pd

# ==========================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================

st.set_page_config(
    page_title="OC Reproductive Simulator",
    page_icon="🧬",
    layout="wide"
)

# ==========================================
# ESTILO
# ==========================================

st.title("OC Reproductive Simulator")
st.caption("Simulador fantástico de reproducción y herencia genética")

st.markdown("""
Este simulador permite configurar dos progenitores y
generar resultados probabilísticos de descendencia.
""")

st.divider()

# ==========================================
# DATOS DE RAZAS Y CATEGORÍAS
# ==========================================

CATEGORIAS = [
    "Linaje humanoide",
    "Linaje feral",
    "Linaje de ultratumba",
    "Linaje marino"
]

RAZAS = [
    "Humano",
    "Vampiro",
    "Lobo",
    "Demonio",
    "Ángel",
    "Elfo",
    "Brujo",
    "Fantasma",
    "Hada",
    "Sirena",
    "Tritón",
    "Kitsune",
    "Otra"
]

# ==========================================
# FUNCIONES DE EFECTOS
# ==========================================

def calcular_efecto(tipo):
    """
    Calcula el multiplicador de concepción.
    Los incrementos son relativos.
    """

    if tipo == "Efecto arcano":
        return random.uniform(1.30, 1.50)

    elif tipo == "Efecto de linaje":
        return random.uniform(2.00, 2.50)

    return 1.00


# ==========================================
# ENCABEZADO
# ==========================================

st.header("1. Configuración de progenitores")

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Progenitor A")

    nombre_a = st.text_input(
        "Nombre del progenitor A",
        "Personaje A"
    )

    edad_a = st.number_input(
        "Edad",
        min_value=18,
        max_value=100,
        value=25,
        key="edad_a"
    )

    categoria_a = st.selectbox(
        "Categoría reproductiva",
        CATEGORIAS,
        key="categoria_a"
    )

    raza_a = st.selectbox(
        "Raza",
        RAZAS,
        key="raza_a"
    )

with col_b:
    st.subheader("Progenitor B")

    nombre_b = st.text_input(
        "Nombre del progenitor B",
        "Personaje B"
    )

    edad_b = st.number_input(
        "Edad",
        min_value=18,
        max_value=100,
        value=25,
        key="edad_b"
    )

    categoria_b = st.selectbox(
        "Categoría reproductiva",
        CATEGORIAS,
        key="categoria_b"
    )

    raza_b = st.selectbox(
        "Raza",
        RAZAS,
        key="raza_b"
    )

st.divider()

# ==========================================
# EFECTOS ESPECIALES
# ==========================================

st.header("2. Efectos especiales")

efecto = st.selectbox(
    "Selecciona el efecto activo",
    [
        "Ninguno",
        "Efecto arcano",
        "Efecto de linaje"
    ]
)

if efecto == "Efecto arcano":
    st.info(
        "Aumenta la probabilidad de concepción "
        "entre un 30 % y un 50 %. "
        "No modifica la herencia racial."
    )

elif efecto == "Efecto de linaje":
    st.info(
        "Aumenta la probabilidad de concepción "
        "entre un 100 % y un 150 %. "
        "También favorece el linaje asociado "
        "con una distribución genética de 90/10."
    )

# ==========================================
# RESUMEN
# ==========================================

st.divider()

st.header("3. Resumen de progenitores")

datos = pd.DataFrame({
    "Característica": [
        "Nombre",
        "Edad",
        "Categoría",
        "Raza"
    ],
    nombre_a: [
        nombre_a,
        edad_a,
        categoria_a,
        raza_a
    ],
    nombre_b: [
        nombre_b,
        edad_b,
        categoria_b,
        raza_b
    ]
})

st.dataframe(
    datos,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# GENERACIÓN DE CONFIGURACIÓN
# ==========================================

st.divider()

if st.button("Generar multiplicador del efecto"):
    multiplicador = calcular_efecto(efecto)

    st.session_state["multiplicador"] = multiplicador

    st.success(
        f"Multiplicador generado: ×{multiplicador:.2f}"
    )

st.caption(
    "Versión inicial del simulador. "
    "Los motores de fertilidad, herencia y gestación "
    "se incorporarán en las siguientes etapas."
)
