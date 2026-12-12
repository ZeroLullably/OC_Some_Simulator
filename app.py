import streamlit as st

from modules.interfaz import mostrar_interfaz
from modules.modo_admin import mostrar_modo_admin
from modules.apariencia import (
    mostrar_controles_apariencia,
    aplicar_tema
)
from modules.historial import mostrar_historial, mostrar_notas


st.set_page_config(
    page_title="OC some simulator",
    page_icon="🧬",
    layout="wide"
)

# Barra lateral
mostrar_modo_admin()
#mostrar_controles_apariencia()

# Contenido principal
st.title("OC some simulator")
st.caption("Concepción, descendencia y herencia fantástica")

mostrar_interfaz()
mostrar_historial()
mostrar_notas()

# Aplicar el tema al final para que sobrescriba
# los estilos propios de los módulos de interfaz.
#aplicar_tema()
