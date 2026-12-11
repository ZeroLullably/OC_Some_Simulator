import streamlit as st

from modules.interfaz import mostrar_interfaz
from modules.modo_admin import mostrar_modo_admin
from modules.historial import mostrar_historial, mostrar_notas


st.set_page_config(
    page_title="OC some simulator",
    page_icon="🧬",
    layout="wide"
)

# Estilos adicionales para acompañar el tema pastel configurado en
# .streamlit/config.toml.
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #fff8fb 0%, #f7fbff 55%, #f5fbf7 100%);
    }
    [data-testid="stHeader"] {
        background: rgba(255, 248, 251, 0.85);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f8e8ef 0%, #eaf2fa 100%);
    }
    div.stButton > button[kind="primary"] {
        background-color: #dfa8bd;
        border: 1px solid #dfa8bd;
        color: #493943;
        border-radius: 12px;
    }
    div.stButton > button {
        border-radius: 10px;
        border-color: #d9c5d0;
    }
    div[data-testid="stExpander"] {
        border: 1px solid #ead8e1;
        border-radius: 12px;
        background-color: rgba(255, 255, 255, 0.72);
    }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #eadde5;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("OC some simulator")
st.caption("Concepción, descendencia y herencia fantástica")

# El acceso Admin aparece en la barra lateral y desbloquea controles
# dentro de la interfaz habitual.
mostrar_modo_admin()
mostrar_interfaz()
mostrar_historial()
mostrar_notas()
