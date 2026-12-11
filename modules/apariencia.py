
import streamlit as st


PALETAS = {
    "Amarillo": {
        "claro": "#FAEDCB",
        "oscuro": "#8C7444"
    },
    "Menta": {
        "claro": "#C9E4DE",
        "oscuro": "#5C9187"
    },
    "Azul": {
        "claro": "#C6DEF1",
        "oscuro": "#5D82A5"
    },
    "Lavanda": {
        "claro": "#DBCDF0",
        "oscuro": "#806A9F"
    },
    "Rosa": {
        "claro": "#F2C6DE",
        "oscuro": "#A56A8A"
    },
    "Durazno": {
        "claro": "#F7D9C4",
        "oscuro": "#A9785B"
    }
}


def mezclar_colores(color_a, color_b, proporcion):
    """Mezcla dos colores HEX. proporcion=0 devuelve A; 1 devuelve B."""

    color_a = color_a.lstrip("#")
    color_b = color_b.lstrip("#")

    a = [int(color_a[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(color_b[i:i + 2], 16) for i in (0, 2, 4)]

    resultado = [
        round(a[i] * (1 - proporcion) + b[i] * proporcion)
        for i in range(3)
    ]

    return "#" + "".join(f"{valor:02X}" for valor in resultado)


def obtener_colores_tema():
    """Devuelve los colores efectivos para la interfaz y las tarjetas PNG."""

    seleccion = st.session_state.get(
        "paletas_aplicadas",
        ["Lavanda"]
    )

    seleccion = [
        nombre for nombre in seleccion
        if nombre in PALETAS
    ]

    if not seleccion:
        seleccion = ["Lavanda"]

    oscuro = st.session_state.get("modo_oscuro", False)

    clave = "oscuro" if oscuro else "claro"

    acentos = [
        PALETAS[nombre][clave]
        for nombre in seleccion[:3]
    ]

    principal = acentos[0]
    secundario = acentos[1] if len(acentos) > 1 else principal
    terciario = acentos[2] if len(acentos) > 2 else principal

    if oscuro:
        fondo_base = "#211F25"
        texto = "#F7F1F4"
        texto_secundario = "#D4C9D1"
        borde = "#514A55"

        fondo = mezclar_colores(fondo_base, principal, 0.13)
        superficie = mezclar_colores("#302D35", principal, 0.16)
        superficie_secundaria = mezclar_colores(
            "#393540", secundario, 0.18
        )
        tarjeta = mezclar_colores("#35313B", terciario, 0.20)

        texto_boton = "#211F25"

    else:
        fondo_base = "#FFFFFF"
        texto = "#514A50"
        texto_secundario = "#786D74"
        borde = "#E4D9DF"

        # El blanco se sustituye por una versión muy clara
        # de los colores seleccionados.
        fondo = mezclar_colores("#FFFFFF", principal, 0.20)
        superficie = mezclar_colores("#FFFFFF", secundario, 0.30)
        superficie_secundaria = mezclar_colores(
            "#FFFFFF", terciario, 0.38
        )
        tarjeta = mezclar_colores("#FFFFFF", principal, 0.25)

        texto_boton = "#514A50"

    return {
        "oscuro": oscuro,
        "acentos": acentos,
        "principal": principal,
        "secundario": secundario,
        "terciario": terciario,
        "fondo": fondo,
        "superficie": superficie,
        "superficie_secundaria": superficie_secundaria,
        "tarjeta": tarjeta,
        "texto": texto,
        "texto_secundario": texto_secundario,
        "texto_boton": texto_boton,
        "borde": borde
    }


def aplicar_tema():
    """Aplica los colores a toda la aplicación Streamlit."""

    c = obtener_colores_tema()

    principal = c["principal"]
    secundario = c["secundario"]
    terciario = c["terciario"]

    st.markdown(
        f"""
        <style>
        :root {{
            --primary-color: {principal};
            --background-color: {c["fondo"]};
            --secondary-background-color: {c["superficie"]};
            --text-color: {c["texto"]};

            --color-principal: {principal};
            --color-secundario: {secundario};
            --color-terciario: {terciario};
            --color-fondo: {c["fondo"]};
            --color-superficie: {c["superficie"]};
            --color-superficie-2: {c["superficie_secundaria"]};
            --color-tarjeta: {c["tarjeta"]};
            --color-texto: {c["texto"]};
            --color-texto-secundario: {c["texto_secundario"]};
            --color-borde: {c["borde"]};
        }}

        /* ---------------------------------------
           FONDO GENERAL
        --------------------------------------- */

        html, body, [data-testid="stAppViewContainer"],
        .stApp, [data-testid="stMain"] {{
            background-color: {c["fondo"]} !important;
            color: {c["texto"]} !important;
        }}

        [data-testid="stHeader"] {{
            background-color: {c["fondo"]} !important;
        }}

        [data-testid="stMainBlockContainer"] {{
            background-color: transparent !important;
        }}

        /* ---------------------------------------
           BARRA LATERAL
        --------------------------------------- */

        [data-testid="stSidebar"] {{
            background-color: {c["superficie"]} !important;
            border-right: 1px solid {c["borde"]} !important;
        }}

        [data-testid="stSidebar"] > div {{
            background-color: {c["superficie"]} !important;
        }}

        [data-testid="stSidebar"] * {{
            color: {c["texto"]};
        }}

        [data-testid="stSidebar"] input,
        [data-testid="stSidebar"] textarea {{
            color: {c["texto"]} !important;
            -webkit-text-fill-color: {c["texto"]} !important;
        }}

        /* ---------------------------------------
           TEXTOS
        --------------------------------------- */

        h1, h2, h3, h4, h5, h6,
        p, label, span, li,
        [data-testid="stMarkdownContainer"],
        [data-testid="stText"],
        [data-testid="stWidgetLabel"] {{
            color: {c["texto"]};
        }}

        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p {{
            color: {c["texto_secundario"]} !important;
        }}

        /* ---------------------------------------
           BOTONES
        --------------------------------------- */

        div.stButton > button,
        [data-testid="stDownloadButton"] button {{
            background-color: {principal} !important;
            color: {c["texto_boton"]} !important;
            border: 1px solid {principal} !important;
            border-radius: 11px !important;
            font-weight: 600 !important;
        }}

        div.stButton > button:hover,
        [data-testid="stDownloadButton"] button:hover {{
            background-color: {secundario} !important;
            border-color: {secundario} !important;
            color: {c["texto_boton"]} !important;
        }}

        div.stButton > button:focus,
        [data-testid="stDownloadButton"] button:focus {{
            box-shadow: 0 0 0 2px {terciario} !important;
        }}

        /* ---------------------------------------
           CAMPOS DE TEXTO
        --------------------------------------- */

        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="select"] > div {{
            background-color: {c["superficie_secundaria"]} !important;
            border-color: {c["borde"]} !important;
            color: {c["texto"]} !important;
        }}

        input, textarea {{
            color: {c["texto"]} !important;
            -webkit-text-fill-color: {c["texto"]} !important;
            caret-color: {principal} !important;
        }}

        input::placeholder,
        textarea::placeholder {{
            color: {c["texto_secundario"]} !important;
            -webkit-text-fill-color: {c["texto_secundario"]} !important;
            opacity: 0.8 !important;
        }}

        /* ---------------------------------------
           MENÚS DESPLEGABLES
        --------------------------------------- */

        div[data-baseweb="popover"],
        ul[data-testid="stSelectboxVirtualDropdown"],
        [role="listbox"] {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
        }}

        li[role="option"] {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
        }}

        li[role="option"]:hover,
        li[aria-selected="true"] {{
            background-color: {c["superficie_secundaria"]} !important;
            color: {c["texto"]} !important;
        }}

        /* ---------------------------------------
           RADIO BUTTONS Y CHECKBOXES
        --------------------------------------- */

        div[role="radiogroup"] label,
        div[data-testid="stCheckbox"] label {{
            background-color: {c["superficie_secundaria"]} !important;
            border-color: {c["borde"]} !important;
            color: {c["texto"]} !important;
            border-radius: 10px !important;
        }}

        div[role="radiogroup"] label:hover {{
            border-color: {principal} !important;
        }}

        div[role="radiogroup"] label p,
        div[role="radiogroup"] label span {{
            color: {c["texto"]} !important;
        }}

        /* ---------------------------------------
           SELECTORES Y SLIDERS
        --------------------------------------- */

        [data-testid="stSlider"] {{
            color: {principal} !important;
        }}

        [data-testid="stSlider"] [role="slider"] {{
            background-color: {principal} !important;
        }}

        [data-testid="stMultiSelect"] span {{
            color: {c["texto"]} !important;
        }}

        /* ---------------------------------------
           ALERTAS Y NOTIFICACIONES
        --------------------------------------- */

        [data-testid="stAlert"] {{
            background-color: {c["superficie_secundaria"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-left: 5px solid {principal} !important;
            border-radius: 12px !important;
            color: {c["texto"]} !important;
        }}

        [data-testid="stAlert"] p,
        [data-testid="stAlert"] span,
        [data-testid="stAlert"] div {{
            color: {c["texto"]} !important;
        }}

        /* ---------------------------------------
           MÉTRICAS
        --------------------------------------- */

        [data-testid="stMetric"] {{
            background-color: {c["tarjeta"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 12px !important;
            padding: 14px !important;
        }}

        [data-testid="stMetric"] label,
        [data-testid="stMetric"] div {{
            color: {c["texto"]} !important;
        }}

        /* ---------------------------------------
           EXPANDERS Y CONTENEDORES
        --------------------------------------- */

        [data-testid="stExpander"] {{
            background-color: {c["tarjeta"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 12px !important;
        }}

        [data-testid="stExpander"] summary,
        [data-testid="stExpander"] summary span {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stVerticalBlockBorderWrapper"] {{
            border-color: {c["borde"]} !important;
            background-color: {c["tarjeta"]} !important;
            border-radius: 12px !important;
        }}

        /* ---------------------------------------
           PESTAÑAS, SEPARADORES Y PROGRESO
        --------------------------------------- */

        [data-baseweb="tab-list"] {{
            background-color: {c["superficie"]} !important;
        }}

        [data-baseweb="tab"] {{
            color: {c["texto"]} !important;
        }}

        hr {{
            border-color: {c["borde"]} !important;
        }}

        [data-testid="stProgress"] > div > div {{
            background-color: {principal} !important;
        }}

        /* ---------------------------------------
           ELEMENTOS DE FORMULARIOS
        --------------------------------------- */

        [data-testid="stNumberInput"] button {{
            background-color: {c["superficie_secundaria"]} !important;
            color: {c["texto"]} !important;
            border-color: {c["borde"]} !important;
        }}

        [data-testid="stDateInput"] input {{
            background-color: {c["superficie_secundaria"]} !important;
            color: {c["texto"]} !important;
        }}

        /* ---------------------------------------
           MULTICOLOR: DETALLES
        --------------------------------------- */

        [data-testid="stSidebar"] [data-testid="stToggle"] div[role="switch"] {{
            background-color: {secundario} !important;
        }}

        ::selection {{
            background-color: {terciario};
            color: {c["texto"]};
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


def mostrar_controles_apariencia():
    """Muestra los controles de personalización en la barra lateral."""

    if "modo_oscuro" not in st.session_state:
        st.session_state["modo_oscuro"] = False

    if "modo_paleta" not in st.session_state:
        st.session_state["modo_paleta"] = "Una paleta"

    if "paletas_aplicadas" not in st.session_state:
        st.session_state["paletas_aplicadas"] = ["Lavanda"]

    with st.sidebar:
        st.divider()
        st.subheader("Apariencia")

        st.toggle(
            "Modo oscuro",
            key="modo_oscuro"
        )

        st.radio(
            "Personalizar colores",
            ["Una paleta", "Combinar"],
            key="modo_paleta"
        )

        if st.session_state["modo_paleta"] == "Una paleta":
            actual = st.session_state["paletas_aplicadas"][0]

            if actual not in PALETAS:
                actual = "Lavanda"

            color = st.selectbox(
                "Elige tu color",
                list(PALETAS.keys()),
                index=list(PALETAS.keys()).index(actual),
                key="paleta_unica"
            )

            st.session_state["paletas_aplicadas"] = [color]

        else:
            actuales = st.session_state["paletas_aplicadas"]

            combinacion = st.multiselect(
                "Elige hasta tres colores",
                list(PALETAS.keys()),
                default=[
                    color for color in actuales
                    if color in PALETAS
                ],
                max_selections=3,
                key="paletas_combinadas"
            )

            if st.button(
                "Aplicar combinación",
                use_container_width=True,
                key="aplicar_combinacion"
            ):
                if not combinacion:
                    st.warning("Selecciona al menos un color.")
                else:
                    st.session_state["paletas_aplicadas"] = (
                        combinacion[:3]
                    )

        st.caption("Vista previa de tu paleta")

        seleccion = st.session_state["paletas_aplicadas"]
        columnas = st.columns(max(1, min(3, len(seleccion))))

        for i, nombre in enumerate(seleccion):
            if nombre not in PALETAS:
                continue

            clave = (
                "oscuro"
                if st.session_state["modo_oscuro"]
                else "claro"
            )

            color = PALETAS[nombre][clave]

            with columnas[i]:
                st.markdown(
                    f"""
                    <div style="
                        height: 35px;
                        border-radius: 8px;
                        background: {color};
                        border: 1px solid rgba(128,128,128,0.25);
                    "></div>
                    <div style="
                        font-size: 11px;
                        text-align: center;
                        margin-top: 4px;
                    ">{nombre}</div>
                    """,
                    unsafe_allow_html=True
                )

    aplicar_tema()
