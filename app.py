import streamlit as st

from modules.interfaz import mostrar_interfaz
from modules.modo_admin import mostrar_modo_admin
from modules.apariencia import mostrar_controles_apariencia
from modules.historial import mostrar_historial, mostrar_notas


st.set_page_config(
    page_title="OC some simulator",
    page_icon="🧬",
    layout="wide"
)

st.title("OC some simulator")
st.caption("Concepción, descendencia y herencia fantástica")

# Controles de administración y apariencia en la barra lateral.
mostrar_modo_admin()
mostrar_controles_apariencia()

# Secciones principales.
mostrar_interfaz()
mostrar_historial()
mostrar_notas()
