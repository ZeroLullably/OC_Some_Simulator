
import streamlit as st


# ==================================================
# PALETA DURAZNO
# ==================================================

PALETA_DURAZNO = {
    "claro": {
        "fondo": "#FFF8F3",
        "superficie": "#FCEDE3",
        "superficie_secundaria": "#F8E1D2",
        "superficie_selector": "#F7E5DA",
        "tarjeta": "#FFF1E8",
        "cabecera_bebe": "#F2D2BE",
        "principal": "#A96845",
        "secundario": "#C88763",
        "terciario": "#E8B28F",
        "texto": "#49352C",
        "texto_secundario": "#765C50",
        "texto_boton": "#FFFFFF",
        "borde": "#E7CDBD",
    },

    "oscuro": {
        "fondo": "#241D1A",
        "superficie": "#322721",
        "superficie_secundaria": "#403027",
        "superficie_selector": "#49352C",
        "tarjeta": "#382B24",
        "cabecera_bebe": "#50382C",
        "principal": "#E8B28F",
        "secundario": "#D69A78",
        "terciario": "#A96845",
        "texto": "#FFF4ED",
        "texto_secundario": "#E4CFC2",
        "texto_boton": "#39251C",
        "borde": "#705343",
    }
}


# ==================================================
# OBTENER COLORES
# ==================================================

def obtener_colores_tema():

    oscuro = st.session_state.get(
        "modo_oscuro",
        False
    )

    clave = "oscuro" if oscuro else "claro"

    colores = dict(PALETA_DURAZNO[clave])

    colores["oscuro"] = oscuro
    colores["paletas"] = ["Durazno"]

    return colores


# ==================================================
# APLICAR TEMA
# ==================================================

def aplicar_tema():

    c = obtener_colores_tema()

    st.markdown(
        f"""
        <style>

        /* ==================================================
           VARIABLES DE COLOR
        ================================================== */

        :root {{
            --primary-color: {c["principal"]};
            --background-color: {c["fondo"]};
            --secondary-background-color: {c["superficie"]};
            --text-color: {c["texto"]};

            --color-principal: {c["principal"]};
            --color-secundario: {c["secundario"]};
            --color-terciario: {c["terciario"]};

            --color-fondo: {c["fondo"]};
            --color-superficie: {c["superficie"]};
            --color-superficie-2: {c["superficie_secundaria"]};
            --color-selector: {c["superficie_selector"]};

            --color-tarjeta: {c["tarjeta"]};
            --color-cabecera-bebe: {c["cabecera_bebe"]};

            --color-texto: {c["texto"]};
            --color-texto-secundario: {c["texto_secundario"]};

            --color-borde: {c["borde"]};
        }}


        /* ==================================================
           FONDO GENERAL
        ================================================== */

        html,
        body,
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {{
            background-color: {c["fondo"]} !important;
            color: {c["texto"]} !important;
        }}

        [data-testid="stHeader"] {{
            background-color: {c["fondo"]} !important;
        }}

        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div,
        [data-testid="stSidebarContent"] {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           TEXTOS
        ================================================== */

        h1, h2, h3, h4, h5, h6,
        p, li, label,
        [data-testid="stMarkdownContainer"],
        [data-testid="stWidgetLabel"],
        [data-testid="stText"],
        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"] {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p,
        small {{
            color: {c["texto_secundario"]} !important;
        }}

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span {{
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           CAMPOS DE TEXTO
        ================================================== */

        [data-testid="stTextInput"] [data-baseweb="input"],
        [data-testid="stNumberInput"] [data-baseweb="input"],
        [data-testid="stTextArea"] [data-baseweb="textarea"],
        [data-testid="stDateInput"] [data-baseweb="input"] {{
            background-color: {c["superficie_selector"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 9px !important;
            box-shadow: none !important;
        }}

        [data-testid="stTextInput"] [data-baseweb="input"] > div,
        [data-testid="stNumberInput"] [data-baseweb="input"] > div,
        [data-testid="stTextArea"] [data-baseweb="textarea"] > div,
        [data-testid="stDateInput"] [data-baseweb="input"] > div {{
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }}

        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stDateInput"] input,
        [data-baseweb="input"] input,
        [data-baseweb="textarea"] textarea {{
            background-color: transparent !important;
            color: {c["texto"]} !important;
            -webkit-text-fill-color: {c["texto"]} !important;
            caret-color: {c["principal"]} !important;
            border: none !important;
            box-shadow: none !important;
            opacity: 1 !important;
        }}

        input::placeholder,
        textarea::placeholder {{
            color: {c["texto_secundario"]} !important;
            -webkit-text-fill-color: {c["texto_secundario"]} !important;
            opacity: 1 !important;
        }}

        [data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
        [data-testid="stNumberInput"] [data-baseweb="input"]:focus-within,
        [data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within,
        [data-testid="stDateInput"] [data-baseweb="input"]:focus-within {{
            border-color: {c["principal"]} !important;
            box-shadow: 0 0 0 1px {c["principal"]} !important;
        }}


        /* ==================================================
           BOTÓN DE MOSTRAR CONTRASEÑA
        ================================================== */

        [data-testid="stTextInput"] button {{
            background-color: {c["superficie_secundaria"]} !important;
            color: {c["texto"]} !important;
            border: none !important;
            box-shadow: none !important;
        }}

        [data-testid="stTextInput"] button svg {{
            color: {c["texto"]} !important;
            fill: {c["texto"]} !important;
        }}


        /* ==================================================
           SELECTORES DESPLEGABLES
        ================================================== */

        [data-baseweb="select"] > div {{
            background-color: {c["superficie_selector"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 9px !important;
            box-shadow: none !important;
        }}

        [data-baseweb="select"] input {{
            color: {c["texto"]} !important;
            -webkit-text-fill-color: {c["texto"]} !important;
        }}

        [data-baseweb="select"] span,
        [data-testid="stSelectbox"] span,
        [data-testid="stMultiSelect"] span {{
            color: {c["texto"]} !important;
        }}

        [data-baseweb="select"] svg {{
            fill: {c["texto"]} !important;
            color: {c["texto"]} !important;
        }}

        [data-baseweb="popover"],
        [data-baseweb="menu"],
        [role="listbox"] {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
            border: 1px solid {c["borde"]} !important;
        }}

        [role="option"],
        [data-baseweb="menu"] li {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
        }}

        [role="option"]:hover,
        [role="option"][aria-selected="true"],
        [data-baseweb="menu"] li:hover {{
            background-color: {c["cabecera_bebe"]} !important;
            color: {c["texto"]} !important;
        }}

        [data-baseweb="tag"] {{
            background-color: {c["cabecera_bebe"]} !important;
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           RADIOS Y CHECKBOXES
        ================================================== */

        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stRadio"] label span,
        [data-testid="stCheckbox"] label span {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stRadio"] [role="radiogroup"] label,
        [data-testid="stCheckbox"] label {{
            background-color: {c["superficie_selector"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 11px !important;
        }}

        [data-testid="stRadio"] [role="radiogroup"] label:hover,
        [data-testid="stCheckbox"] label:hover {{
            background-color: {c["cabecera_bebe"]} !important;
            border-color: {c["principal"]} !important;
        }}

        [data-testid="stRadio"] [role="radiogroup"] label:has(input:checked) {{
            background-color: {c["cabecera_bebe"]} !important;
            border-color: {c["principal"]} !important;
        }}

        /* Círculo exterior del radio */

        [data-baseweb="radio"] > div:first-child {{
            background-color: transparent !important;
            border: 2px solid {c["secundario"]} !important;
            box-shadow: none !important;
        }}

        /* Círculo interior cuando está seleccionado */

        [data-baseweb="radio"] input:checked + div {{
            border-color: {c["principal"]} !important;
            background-color: transparent !important;
        }}

        [data-baseweb="radio"] input:checked + div > div {{
            background-color: {c["principal"]} !important;
            border-color: {c["principal"]} !important;
        }}

        /* Checkbox */

        [data-baseweb="checkbox"] > div:first-child {{
            border-color: {c["secundario"]} !important;
        }}

        [data-baseweb="checkbox"] input:checked + div {{
            background-color: {c["principal"]} !important;
            border-color: {c["principal"]} !important;
        }}


        /* ==================================================
           TARJETAS DE SELECCIÓN
        ================================================== */

        div[class*="st-key-linaje_"] [role="radiogroup"] label,
        div[class*="st-key-raza_"] [role="radiogroup"] label,
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"] label,
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] label,
        div[class*="st-key-categoria_feral_"] [role="radiogroup"] label,
        div[class*="st-key-mixto_feral_"] [role="radiogroup"] label {{
            background-color: {c["superficie_selector"]} !important;
            border: 1px solid {c["borde"]} !important;
            color: {c["texto"]} !important;
            border-radius: 11px !important;
        }}

        div[class*="st-key-linaje_"] [role="radiogroup"] label:has(input:checked),
        div[class*="st-key-raza_"] [role="radiogroup"] label:has(input:checked),
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"] label:has(input:checked),
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] label:has(input:checked),
        div[class*="st-key-categoria_feral_"] [role="radiogroup"] label:has(input:checked),
        div[class*="st-key-mixto_feral_"] [role="radiogroup"] label:has(input:checked) {{
            background-color: {c["cabecera_bebe"]} !important;
            border-color: {c["principal"]} !important;
        }}


        /* ==================================================
           SLIDERS
        ================================================== */

        [data-testid="stSlider"] {{
            color: {c["principal"]} !important;
        }}

        [data-testid="stSlider"] [role="slider"] {{
            background-color: {c["principal"]} !important;
            border-color: {c["principal"]} !important;
        }}

        [data-testid="stSlider"] [data-testid="stThumbValue"] {{
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           BOTONES GENERALES
        ================================================== */

        [data-testid="stAppViewContainer"] div.stButton > button,
        [data-testid="stAppViewContainer"] [data-testid="stDownloadButton"] button {{
            background-color: {c["principal"]} !important;
            color: {c["texto_boton"]} !important;
            border: 1px solid {c["principal"]} !important;
            border-radius: 11px !important;
            font-weight: 600 !important;
            box-shadow: none !important;
        }}

        [data-testid="stAppViewContainer"] div.stButton > button *,
        [data-testid="stAppViewContainer"] [data-testid="stDownloadButton"] button * {{
            color: {c["texto_boton"]} !important;
        }}

        [data-testid="stAppViewContainer"] div.stButton > button:hover,
        [data-testid="stAppViewContainer"] [data-testid="stDownloadButton"] button:hover {{
            background-color: {c["secundario"]} !important;
            border-color: {c["secundario"]} !important;
        }}

        /* Controles + y - de los campos numéricos */

        [data-testid="stNumberInput"] button {{
            background-color: {c["superficie_secundaria"]} !important;
            color: {c["texto"]} !important;
            border: none !important;
            box-shadow: none !important;
        }}

        [data-testid="stNumberInput"] button:hover {{
            background-color: {c["cabecera_bebe"]} !important;
        }}

        [data-testid="stNumberInput"] button svg {{
            fill: {c["texto"]} !important;
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           AVISOS NATIVOS
        ================================================== */

        [data-testid="stAlert"] {{
            background-color: {c["superficie"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 12px !important;
            color: {c["texto"]} !important;
            box-shadow: none !important;
        }}

        [data-testid="stAlert"] > div {{
            border: none !important;
            box-shadow: none !important;
        }}

        [data-testid="stAlert"] *,
        [data-testid="stAlert"] p,
        [data-testid="stAlert"] span {{
            color: {c["texto"]} !important;
            fill: {c["texto"]} !important;
        }}


        /* ==================================================
           MÉTRICAS
        ================================================== */

        [data-testid="stMetric"] {{
            background-color: {c["tarjeta"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 13px !important;
            padding: 12px !important;
        }}

        [data-testid="stMetric"] * {{
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           TARJETAS DE BEBÉS Y EXPANSORES
        ================================================== */

        [data-testid="stExpander"] {{
            background-color: {c["tarjeta"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 13px !important;
            overflow: hidden !important;
        }}

        [data-testid="stExpander"] details {{
            background-color: {c["tarjeta"]} !important;
            border: none !important;
        }}

        [data-testid="stExpander"] summary {{
            background-color: {c["cabecera_bebe"]} !important;
            color: {c["texto"]} !important;
            border-bottom: 1px solid {c["borde"]} !important;
        }}

        [data-testid="stExpander"] summary * {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stExpander"] details > div {{
            background-color: {c["tarjeta"]} !important;
            color: {c["texto"]} !important;
        }}

        [data-testid="stExpander"] details > div * {{
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           SEPARADORES Y PESTAÑAS
        ================================================== */

        hr {{
            border-color: {c["borde"]} !important;
        }}

        [data-baseweb="tab-list"] {{
            background-color: {c["superficie"]} !important;
        }}

        [data-baseweb="tab"] {{
            color: {c["texto"]} !important;
        }}


        /* ==================================================
           SELECCIÓN DE TEXTO
        ================================================== */

        ::selection {{
            background-color: {c["secundario"]};
            color: #FFFFFF;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# CONTROLES DE APARIENCIA
# ==================================================

def mostrar_controles_apariencia():

    if "modo_oscuro" not in st.session_state:
        st.session_state["modo_oscuro"] = False

    # Por ahora solamente utilizamos Durazno.
    st.session_state["paletas_aplicadas"] = ["Durazno"]

    with st.sidebar:

        st.divider()
        st.subheader("Apariencia")

        st.toggle(
            "Modo oscuro",
            key="modo_oscuro"
        )

        colores = obtener_colores_tema()

        st.markdown(
            f"""
            <div style="
                margin-top: 15px;
                margin-bottom: 8px;
                color: {colores["texto"]};
                font-weight: 600;
            ">
                Paleta activa
            </div>

            <div style="
                display: flex;
                align-items: center;
                gap: 10px;
                padding: 10px;
                border: 1px solid {colores["borde"]};
                border-radius: 10px;
                background: {colores["superficie_selector"]};
            ">
                <div style="
                    width: 30px;
                    height: 30px;
                    border-radius: 8px;
                    background: {colores["principal"]};
                "></div>

                <div style="
                    color: {colores["texto"]};
                    font-weight: 600;
                ">
                    Durazno
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
