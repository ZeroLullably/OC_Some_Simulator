import streamlit as st


PALETAS = {
    "Amarillo": {
        "claro": "#FAEDCB",
        "oscuro": "#8C7444",
        "acento_claro": "#92743A",
        "acento_oscuro": "#E8CB83"
    },
    "Menta": {
        "claro": "#C9E4DE",
        "oscuro": "#5C9187",
        "acento_claro": "#477F73",
        "acento_oscuro": "#9AD8CB"
    },
    "Azul": {
        "claro": "#C6DEF1",
        "oscuro": "#5D82A5",
        "acento_claro": "#527A9D",
        "acento_oscuro": "#A4CBEA"
    },
    "Lavanda": {
        "claro": "#DBCDF0",
        "oscuro": "#806A9F",
        "acento_claro": "#80649F",
        "acento_oscuro": "#C5ADE8"
    },
    "Rosa": {
        "claro": "#F2C6DE",
        "oscuro": "#A56A8A",
        "acento_claro": "#A45D82",
        "acento_oscuro": "#E9A9CC"
    },
    "Durazno": {
        "claro": "#F7D9C4",
        "oscuro": "#A9785B",
        "acento_claro": "#A66D4D",
        "acento_oscuro": "#E8B28F"
    }
}


def mezclar_colores(color_a, color_b, proporcion):
    """Mezcla dos colores HEX."""

    color_a = color_a.lstrip("#")
    color_b = color_b.lstrip("#")

    a = [
        int(color_a[i:i + 2], 16)
        for i in (0, 2, 4)
    ]

    b = [
        int(color_b[i:i + 2], 16)
        for i in (0, 2, 4)
    ]

    resultado = [
        round(
            a[i] * (1 - proporcion)
            + b[i] * proporcion
        )
        for i in range(3)
    ]

    return "#" + "".join(
        f"{valor:02X}"
        for valor in resultado
    )


def obtener_colores_tema():
    """Obtiene los colores activos de la aplicación."""

    seleccion = st.session_state.get(
        "paletas_aplicadas",
        ["Lavanda"]
    )

    seleccion = [
        nombre
        for nombre in seleccion
        if nombre in PALETAS
    ][:3]

    if not seleccion:
        seleccion = ["Lavanda"]

    oscuro = st.session_state.get(
        "modo_oscuro",
        False
    )

    clave = "oscuro" if oscuro else "claro"

    clave_acento = (
        "acento_oscuro"
        if oscuro
        else "acento_claro"
    )

    fondos = [
        PALETAS[nombre][clave]
        for nombre in seleccion
    ]

    acentos = [
        PALETAS[nombre][clave_acento]
        for nombre in seleccion
    ]

    principal = acentos[0]

    secundario = (
        acentos[1]
        if len(acentos) > 1
        else principal
    )

    terciario = (
        acentos[2]
        if len(acentos) > 2
        else principal
    )

    fondo_paleta = fondos[0]

    fondo_secundario = (
        fondos[1]
        if len(fondos) > 1
        else fondo_paleta
    )

    fondo_terciario = (
        fondos[2]
        if len(fondos) > 2
        else fondo_paleta
    )

    if oscuro:
        texto = "#F8F3F6"
        texto_secundario = "#D8CDD5"
        texto_boton = "#FFFFFF"

        fondo = mezclar_colores(
            "#211F25",
            fondo_paleta,
            0.18
        )

        superficie = mezclar_colores(
            "#302C34",
            fondo_secundario,
            0.24
        )

        superficie_secundaria = mezclar_colores(
            "#39343D",
            fondo_terciario,
            0.28
        )

        tarjeta = mezclar_colores(
            "#353039",
            fondo_paleta,
            0.24
        )

        borde = mezclar_colores(
            "#6A606B",
            principal,
            0.25
        )

    else:
        texto = "#51464D"
        texto_secundario = "#766971"
        texto_boton = "#FFFFFF"

        fondo = mezclar_colores(
            "#FFFFFF",
            fondo_paleta,
            0.42
        )

        superficie = mezclar_colores(
            "#FFFFFF",
            fondo_secundario,
            0.55
        )

        superficie_secundaria = mezclar_colores(
            "#FFFFFF",
            fondo_terciario,
            0.62
        )

        tarjeta = mezclar_colores(
            "#FFFFFF",
            fondo_paleta,
            0.48
        )

        borde = mezclar_colores(
            "#D9CFD4",
            fondo_paleta,
            0.45
        )

    return {
        "oscuro": oscuro,
        "paletas": seleccion,
        "acentos": acentos,
        "fondos_paleta": fondos,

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
    """Aplica la paleta activa a los componentes de Streamlit."""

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

            --color-acento: {principal};
        }}

        /* ==================================
           FONDO GENERAL
        ================================== */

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

        /* ==================================
           TEXTOS
        ================================== */

        h1, h2, h3, h4, h5, h6,
        p, li, label,
        [data-testid="stMarkdownContainer"],
        [data-testid="stWidgetLabel"],
        [data-testid="stText"],
        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"],
        [data-testid="stMetricDelta"] {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p,
        small {{
            color: {c["texto_secundario"]} !important;
        }}

        /* ==================================
           BARRA LATERAL
        ================================== */

        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div,
        [data-testid="stSidebarContent"] {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
        }}

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] div {{
            color: {c["texto"]};
        }}

        /* ==================================
           CAMPOS DE TEXTO Y NÚMEROS
        ================================== */

        [data-baseweb="input"] > div,
        [data-baseweb="textarea"] > div,
        [data-testid="stNumberInput"] [data-baseweb="input"] > div,
        [data-testid="stDateInput"] [data-baseweb="input"] > div {{
            background-color: {c["superficie_secundaria"]} !important;
            border: 1px solid {c["borde"]} !important;
            color: {c["texto"]} !important;
            box-shadow: none !important;
        }}

        input,
        textarea {{
            background-color: transparent !important;
            color: {c["texto"]} !important;
            -webkit-text-fill-color: {c["texto"]} !important;
            caret-color: {principal} !important;
        }}

        input::placeholder,
        textarea::placeholder {{
            color: {c["texto_secundario"]} !important;
            -webkit-text-fill-color: {c["texto_secundario"]} !important;
            opacity: 1 !important;
        }}

        /* ==================================
           SELECTBOX Y MULTISELECT
        ================================== */

        [data-baseweb="select"] > div {{
            background-color: {c["superficie_secundaria"]} !important;
            border: 1px solid {c["borde"]} !important;
            color: {c["texto"]} !important;
            box-shadow: none !important;
        }}

        [data-baseweb="select"] *,
        [data-testid="stSelectbox"] *,
        [data-testid="stMultiSelect"] * {{
            color: {c["texto"]} !important;
        }}

        [data-baseweb="select"] input {{
            color: {c["texto"]} !important;
            -webkit-text-fill-color: {c["texto"]} !important;
        }}

        [data-baseweb="popover"],
        [data-baseweb="menu"],
        [role="listbox"],
        ul[data-testid="stSelectboxVirtualDropdown"] {{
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
            background-color: {c["superficie_secundaria"]} !important;
            color: {c["texto"]} !important;
        }}

        /* ==================================
           RADIO Y CHECKBOX
        ================================== */

        input[type="radio"],
        input[type="checkbox"] {{
            accent-color: {principal} !important;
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
            background-color: {c["superficie_secundaria"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 11px !important;
        }}

        [data-testid="stRadio"] [role="radiogroup"] label:hover,
        [data-testid="stCheckbox"] label:hover {{
            background-color: {c["tarjeta"]} !important;
            border-color: {principal} !important;
        }}

        [data-testid="stRadio"] [role="radiogroup"] label p,
        [data-testid="stRadio"] [role="radiogroup"] label span {{
            color: {c["texto"]} !important;
        }}

        /* ==================================
           SELECTORES DE TARJETA DE INTERFAZ
        ================================== */

        div[class*="st-key-linaje_"] [role="radiogroup"] label,
        div[class*="st-key-raza_"] [role="radiogroup"] label,
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"] label,
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] label,
        div[class*="st-key-categoria_feral_"] [role="radiogroup"] label,
        div[class*="st-key-mixto_feral_"] [role="radiogroup"] label {{
            background-color: {c["superficie_secundaria"]} !important;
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

        div[class*="st-key-linaje_"] [role="radiogroup"] label:hover,
        div[class*="st-key-raza_"] [role="radiogroup"] label:hover,
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"] label:hover,
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] label:hover,
        div[class*="st-key-categoria_feral_"] [role="radiogroup"] label:hover,
        div[class*="st-key-mixto_feral_"] [role="radiogroup"] label:hover {{
            background-color: {c["tarjeta"]} !important;
            border-color: {principal} !important;
        }}

        /* ==================================
           SLIDERS
        ================================== */

        [data-testid="stSlider"] {{
            color: {principal} !important;
        }}

        [data-testid="stSlider"] [role="slider"] {{
            background-color: {principal} !important;
            border-color: {principal} !important;
        }}

        [data-testid="stSlider"] [data-testid="stThumbValue"] {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stSlider"] [data-baseweb="slider"] div {{
            accent-color: {principal} !important;
        }}

        /* ==================================
           BOTONES
        ================================== */

        [data-testid="stAppViewContainer"] div.stButton > button,
        [data-testid="stAppViewContainer"] [data-testid="stDownloadButton"] button {{
            background-color: {principal} !important;
            color: {c["texto_boton"]} !important;
            border: 1px solid {principal} !important;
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
            background-color: {secundario} !important;
            border-color: {secundario} !important;
        }}

        /* ==================================
           ALERTAS NATIVAS
        ================================== */

        [data-testid="stAlert"] {{
            background-color: {c["superficie_secundaria"]} !important;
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

        /* ==================================
           TARJETAS Y MÉTRICAS
        ================================== */

        [data-testid="stMetric"],
        [data-testid="stExpander"],
        [data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: {c["tarjeta"]} !important;
            border: 1px solid {c["borde"]} !important;
            border-radius: 13px !important;
        }}

        [data-testid="stMetric"] *,
        [data-testid="stExpander"] *,
        [data-testid="stVerticalBlockBorderWrapper"] * {{
            color: {c["texto"]} !important;
        }}

        [data-testid="stExpander"] summary {{
            background-color: {c["tarjeta"]} !important;
        }}

        /* ==================================
           PESTAÑAS Y SEPARADORES
        ================================== */

        [data-baseweb="tab-list"] {{
            background-color: {c["superficie"]} !important;
        }}

        [data-baseweb="tab"] {{
            color: {c["texto"]} !important;
        }}

        hr {{
            border-color: {c["borde"]} !important;
        }}

        /* ==================================
           NÚMEROS
        ================================== */

        [data-testid="stNumberInput"] button {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
            border-color: {c["borde"]} !important;
        }}

        [data-testid="stNumberInput"] button * {{
            color: {c["texto"]} !important;
        }}

        /* ==================================
           TOOLTIP
        ================================== */

        [data-testid="stTooltipContent"] {{
            background-color: {c["superficie"]} !important;
            color: {c["texto"]} !important;
        }}

        ::selection {{
            background-color: {terciario};
            color: #FFFFFF;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


def mostrar_controles_apariencia():
    """Muestra los controles de apariencia en la barra lateral."""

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
                    color
                    for color in actuales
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
                    st.warning(
                        "Selecciona al menos un color."
                    )
                else:
                    st.session_state["paletas_aplicadas"] = (
                        combinacion[:3]
                    )

        st.caption("Vista previa de tu paleta")

        seleccion = st.session_state["paletas_aplicadas"]

        columnas = st.columns(
            max(1, min(3, len(seleccion)))
        )

        clave = (
            "oscuro"
            if st.session_state["modo_oscuro"]
            else "claro"
        )

        for i, nombre in enumerate(seleccion):
            if nombre not in PALETAS:
                continue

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
                        color: {obtener_colores_tema()["texto"]};
                    ">{nombre}</div>
                    """,
                    unsafe_allow_html=True
                )
