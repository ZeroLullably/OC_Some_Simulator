
import streamlit as st

from modules.interfaz import mostrar_interfaz
from modules.modo_admin import mostrar_modo_admin

from modules.historial import (
    mostrar_historial,
    mostrar_notas
)


# ==============================================
# CONFIGURACIÓN GENERAL
# ==============================================

st.set_page_config(
    page_title="OC some simulator",
    page_icon="🧬",
    layout="wide"
)

st.title("OC some simulator")
st.caption("Concepción, descendencia y herencia fantástica")


# ==============================================
# MODO ADMIN
# ==============================================

mostrar_modo_admin()


# ==============================================
# INTERFAZ NORMAL
# ==============================================

mostrar_interfaz()


# ==============================================
# HISTORIAL Y TARJETAS
# ==============================================

mostrar_historial()


# ==============================================
# NOTAS
# ==============================================

mostrar_notas()
