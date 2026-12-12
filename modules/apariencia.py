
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

        /* ==========================================
           VARIABLES GENERALES
        ========================================== */

        :root {{
            /* Streamlit theme tokens used by built-in widgets. */
            --st-primary-color: {c["principal"]};
            --st-background-color: {c["fondo"]};
            --st-secondary-background-color: {c["superficie"]};
            --st-text-color: {c["texto"]};
            --st-border-color: {c["borde"]};
            --st-widget-border-color: {c["borde"]};

            /* Legacy and app-specific tokens. */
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


        /* ==========================================
           FONDO GENERAL
        ========================================== */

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

        [data-testid="stMainBlockContainer"] {{
            color: {c["texto"]} !important;
        }}


        /* ==========================================
           TEXTOS
        ========================================== */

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


        /* ==========================================
           BARRA LATERAL
        ========================================== */

        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div,
        [data-testid="stSidebarContent"] {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
        }}

        [data-testid="stSidebar"] {{
            border-right: 1px solid {c["borde"]} !important;
            box-shadow: none !important;
        }}

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span {{
            color: {c["texto"]} !important;
        }}


        /* ==========================================
           CAMPOS DE TEXTO Y CONTRASEÑA
        ========================================== */

        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stDateInput"] input,
        [data-baseweb="input"] input,
        [data-baseweb="textarea"] textarea {{
            background-color: {c["superficie_selector"]} !important;
            color: {c["texto"]} !important;
            -webkit-text-fill-color: {c["texto"]} !important;
            caret-color: {c["principal"]} !important;
            border-color: {c["borde"]} !important;
            opacity: 1 !important;
        }}

        /* Keep native controls aligned with the active palette. */
        [data-testid="stTextInput"],
        [data-testid="stNumberInput"],
        [data-testid="stTextArea"],
        [data-testid="stDateInput"],
        [data-baseweb="input"],
        [data-baseweb="textarea"] {{
            color-scheme: {"dark" if c["oscuro"] else "light"};
        }}

        [data-testid="stTextInput"] [data-baseweb="input"] > div,
        [data-testid="stNumberInput"] [data-baseweb="input"] > div,
        [data-testid="stDateInput"] [data-baseweb="input"] > div,
        [data-testid="stTextArea"] [data-baseweb="textarea"] > div,
        [data-testid="stTextInput"] div[data-baseweb="base-input"],
        [data-testid="stNumberInput"] div[data-baseweb="base-input"],
        [data-testid="stDateInput"] div[data-baseweb="base-input"] {{
            background-color: {c["superficie_selector"]} !important;
            border: 1px solid {c["borde"]} !important;
            outline: none !important;
            box-shadow: none !important;
        }}

        /* Streamlit/BaseWeb may put the visible outline on a nested wrapper. */
        [data-testid="stTextInput"] [data-baseweb="input"],
        [data-testid="stTextInput"] [data-baseweb="input"] *,
        [data-testid="stNumberInput"] [data-baseweb="input"],
        [data-testid="stNumberInput"] [data-baseweb="input"] *,
        [data-testid="stDateInput"] [data-baseweb="input"],
        [data-testid="stDateInput"] [data-baseweb="input"] *,
        [data-testid="stTextArea"] [data-baseweb="textarea"],
        [data-testid="stTextArea"] [data-baseweb="textarea"] * {{
            border-color: {c["borde"]} !important;
            outline-color: {c["borde"]} !important;
        }}

        [data-testid="stTextInput"] [data-baseweb="input"]:focus-within *,
        [data-testid="stNumberInput"] [data-baseweb="input"]:focus-within *,
        [data-testid="stDateInput"] [data-baseweb="input"]:focus-within *,
        [data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within * {{
            border-color: {c["principal"]} !important;
            outline-color: {c["principal"]} !important;
        }}

        [data-testid="stTextInput"] [data-baseweb="input"]:focus-within > div,
        [data-testid="stNumberInput"] [data-baseweb="input"]:focus-within > div,
        [data-testid="stDateInput"] [data-baseweb="input"]:focus-within > div,
        [data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within > div {{
            border-color: {c["principal"]} !important;
            outline: none !important;
            box-shadow: 0 0 0 1px {c["principal"]} !important;
        }}

        input::placeholder,
        textarea::placeholder {{
            color: {c["texto_secundario"]} !important;
            -webkit-text-fill-color: {c["texto_secundario"]} !important;
            opacity: 1 !important;
        }}

        [data-testid="stTextInput"] button {{
            background-color: transparent !important;
            color: {c["texto"]} !important;
            border: 0 !important;
            border-radius: 0 !important;
            box-shadow: none !important;
        }}

        [data-testid="stTextInput"] button:focus-visible {{
            outline: 2px solid {c["principal"]} !important;
            outline-offset: -2px !important;
        }}

        [data-testid="stTextInput"] button svg {{
            color: {c["texto"]} !important;
            fill: {c["texto"]} !important;
        }}


        /* ==========================================
           SELECTORES Y MENÚS DESPLEGABLES
        ========================================== */

        [data-baseweb="select"] > div {{
            background-color: {c["superficie_selector"]} !important;
            border: 1px solid {c["borde"]} !important;
            color: {c["texto"]} !important;
            box-shadow: none !important;
        }}

        [data-baseweb="select"] *,
        [data-testid="stSelectbox"] *,
        [data-testid="stMultiSelect"] * {{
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


        /* ==========================================
           RADIOS Y CHECKBOXES
        ========================================== */

        input[type="radio"],
        input[type="checkbox"] {{
            accent-color: {c["principal"]} !important;
        }}

        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stRadio"] label *,
        [data-testid="stCheckbox"] label * {{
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

        [data-baseweb="radio"] > div:first-child {{
            border-color: {c["borde"]} !important;
            background-color: {c["superficie_selector"]} !important;
        }}

        [data-baseweb="radio"] > div:first-child > div {{
            background-color: {c["superficie_selector"]} !important;
            box-shadow: none !important;
        }}

        [data-baseweb="radio"]:has(input:checked) > div:first-child {{
            border-color: {c["principal"]} !important;
            background-color: {c["principal"]} !important;
        }}

        [data-baseweb="radio"]:has(input:checked) > div:first-child > div {{
            background-color: {c["principal"]} !important;
        }}

        [data-baseweb="radio"] input:checked + div,
        [data-baseweb="radio"] input:checked ~ div {{
            border-color: {c["principal"]} !important;
            background-color: {c["principal"]} !important;
        }}


        /* ==========================================
           TARJETAS DE SELECCIÓN DE LINAJE Y RAZA
        ========================================== */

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

        div[class*="st-key-linaje_"] [role="radiogroup"] label *,
        div[class*="st-key-raza_"] [role="radiogroup"] label *,
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"] label *,
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] label *,
        div[class*="st-key-categoria_feral_"] [role="radiogroup"] label *,
        div[class*="st-key-mixto_feral_"] [role="radiogroup"] label * {{
            color: {c["texto"]} !important;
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


        /* ==========================================
           SLIDERS
        ========================================== */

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


        /* ==========================================
           BOTONES
        ========================================== */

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

        [data-testid="stNumberInput"] button {{
            background-color: {c["superficie_secundaria"]} !important;
            color: {c["texto"]} !important;
            border: 1px solid {c["borde"]} !important;
            box-shadow: none !important;
        }}

        [data-testid="stNumberInput"] button * {{
            color: {c["texto"]} !important;
        }}


        /* ==========================================
           AVISOS NATIVOS
        ========================================== */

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


        /* ==========================================
           MÉTRICAS
        ========================================== */

        [data-testid="stMetric"] {{
            background-color: {c["tarjeta"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 13px !important;
            padding: 12px !important;
        }}

        [data-testid="stMetric"] * {{
            color: {c["texto"]} !important;
        }}


        /* ==========================================
           TARJETAS DE BEBÉS / EXPANSORES
        ========================================== */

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


        /* ==========================================
           SEPARADORES Y PESTAÑAS
        ========================================== */

        hr {{
            border-color: {c["borde"]} !important;
        }}

        [data-baseweb="tab-list"] {{
            background-color: {c["superficie"]} !important;
        }}

        [data-baseweb="tab"] {{
            color: {c["texto"]} !important;
        }}


        /* ==========================================
           SELECCIÓN DE TEXTO
        ========================================== */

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

    # Por ahora, la aplicación trabaja exclusivamente
    # con la paleta Durazno.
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
            f'<div style="margin:15px 0 8px;color:{colores["texto"]};font-weight:600">Paleta activa</div>'
            f'<div style="display:flex;align-items:center;gap:10px;padding:10px;border:1px solid {colores["borde"]};border-radius:10px;background:{colores["superficie_selector"]}">'
            f'<span style="display:block;width:30px;height:30px;flex:0 0 30px;border-radius:8px;background:{colores["principal"]}"></span>'
            f'<span style="color:{colores["texto"]};font-weight:600">Durazno</span></div>',
            unsafe_allow_html=True,
        )
