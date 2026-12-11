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


def aplicar_tema():
    """Aplica los colores seleccionados a la interfaz."""

    seleccion = st.session_state.get(
        "paletas_aplicadas",
        ["Lavanda"]
    )

    if not seleccion:
        seleccion = ["Lavanda"]

    oscuro = st.session_state.get("modo_oscuro", False)

    colores = [
        PALETAS[nombre]["oscuro" if oscuro else "claro"]
        for nombre in seleccion
        if nombre in PALETAS
    ]

    if not colores:
        colores = [
            PALETAS["Lavanda"]["oscuro" if oscuro else "claro"]
        ]

    principal = colores[0]
    secundario = colores[1] if len(colores) > 1 else principal
    terciario = colores[2] if len(colores) > 2 else principal

    if oscuro:
        fondo = "#211F25"
        superficie = "#302D35"
        superficie_secundaria = "#393540"
        texto = "#F5EFF2"
        texto_secundario = "#D2C7D0"
        borde = "#514B57"
        fondo_tarjeta = "#35313B"
    else:
        fondo = "#FBF8F5"
        superficie = "#FFFFFF"
        superficie_secundaria = "#F8F4F7"
        texto = "#514A50"
        texto_secundario = "#786D74"
        borde = "#E7DFE3"
        fondo_tarjeta = "#FFFFFF"

    st.markdown(
        f"""
        <style>
        :root {{
            --primary-color: {principal};
            --background-color: {fondo};
            --secondary-background-color: {superficie};
            --text-color: {texto};
        }}

        .stApp {{
            background-color: {fondo};
            color: {texto};
        }}

        [data-testid="stHeader"] {{
            background-color: {fondo};
        }}

        [data-testid="stSidebar"] {{
            background-color: {superficie};
        }}

        [data-testid="stSidebar"] * {{
            color: {texto};
        }}

        h1, h2, h3, h4, p, label, span {{
            color: {texto};
        }}

        [data-testid="stCaptionContainer"] p {{
            color: {texto_secundario};
        }}

        div.stButton > button {{
            background-color: {principal};
            color: {texto};
            border: 1px solid {borde};
            border-radius: 11px;
        }}

        div.stButton > button:hover {{
            border-color: {secundario};
            color: {texto};
            background-color: {secundario};
        }}

        div.stButton > button[kind="primary"] {{
            background-color: {principal};
            color: {texto};
            border: 1px solid {principal};
        }}

        div[data-testid="stExpander"] {{
            background-color: {fondo_tarjeta};
            border: 1px solid {borde};
            border-radius: 12px;
        }}

        div[data-testid="stVerticalBlockBorderWrapper"] {{
            border-color: {borde};
            background-color: {fondo_tarjeta};
            border-radius: 12px;
        }}

        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div {{
            background-color: {superficie_secundaria};
            border-color: {borde};
            color: {texto};
        }}

        input, textarea {{
            color: {texto} !important;
        }}

        div[role="radiogroup"] label {{
            background-color: {superficie_secundaria};
            border-color: {borde};
            border-radius: 10px;
        }}

        div[role="radiogroup"] label:hover {{
            border-color: {principal};
        }}

        div[data-testid="stMetric"] {{
            background-color: {fondo_tarjeta};
            border: 1px solid {borde};
            border-radius: 12px;
            padding: 12px;
        }}

        div[data-testid="stAlert"] {{
            border-radius: 12px;
        }}

        hr {{
            border-color: {borde};
        }}

        [data-testid="stSlider"] [data-baseweb="slider"] {{
            color: {principal};
        }}

        /* Los tres colores elegidos se distribuyen entre detalles. */
        div.stButton:nth-of-type(3n) > button {{
            border-color: {terciario};
        }}

        div.stButton:nth-of-type(2n) > button {{
            border-color: {secundario};
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


def mostrar_controles_apariencia():
    """Muestra los controles de paleta en la barra lateral."""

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
            color = st.selectbox(
                "Elige tu color",
                list(PALETAS.keys()),
                index=list(PALETAS.keys()).index(
                    st.session_state["paletas_aplicadas"][0]
                    if st.session_state["paletas_aplicadas"][0]
                    in PALETAS else "Lavanda"
                ),
                key="paleta_unica"
            )

            st.session_state["paletas_aplicadas"] = [color]

        else:
            combinacion = st.multiselect(
                "Elige hasta tres colores",
                list(PALETAS.keys()),
                default=st.session_state["paletas_aplicadas"],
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

        seleccion_actual = st.session_state["paletas_aplicadas"]

        st.caption("Vista previa de tu paleta")

        columnas = st.columns(min(3, len(seleccion_actual)))

        for i, nombre in enumerate(seleccion_actual):
            color = PALETAS[nombre][
                "oscuro" if st.session_state["modo_oscuro"] else "claro"
            ]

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
