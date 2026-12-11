import random
import streamlit as st

from modules.configuracion import (
    MESES,
    CATEGORIAS,
    RAZAS_POR_CATEGORIA
)

from modules.reproduccion import calcular_concepcion

from modules.bebes import (
    calcular_numero_bebes,
    generar_hermanos
)


def crear_progenitor(columna, letra):

    with columna:

        st.subheader(f"Progenitor {letra}")

        nombre = st.text_input(
            "Nombre",
            value=f"Personaje {letra}",
            key=f"nombre_{letra}"
        )

        edad = st.number_input(
            "Edad",
            min_value=18,
            max_value=100,
            value=25,
            key=f"edad_{letra}"
        )

        categoria = st.selectbox(
            "Categoría reproductiva",
            CATEGORIAS,
            key=f"categoria_{letra}"
        )

        razas_disponibles = RAZAS_POR_CATEGORIA[categoria]

        raza = st.selectbox(
            "Raza",
            razas_disponibles,
            key=f"raza_{letra}"
        )

        if raza == "Otra":

            raza_personalizada = st.text_input(
                "Nombre de la raza personalizada",
                key=f"otra_{letra}"
            )

            if raza_personalizada.strip():
                raza = raza_personalizada.strip()

        return {
            "nombre": nombre,
            "edad": edad,
            "categoria": categoria,
            "raza": raza
        }


def mostrar_interfaz():

    # ==============================================
    # 1. CONFIGURACIÓN DE PROGENITORES
    # ==============================================

    st.header("1. Configuración de progenitores")

    col_a, col_b = st.columns(2)

    progenitor_a = crear_progenitor(col_a, "A")
    progenitor_b = crear_progenitor(col_b, "B")

    st.divider()

    # ==============================================
    # 2. CONFIGURACIÓN REPRODUCTIVA
    # ==============================================

    st.header("2. Configuración reproductiva")

    gestante = st.radio(
        "¿Qué progenitor llevará el embarazo?",
        ["Progenitor A", "Progenitor B"],
        horizontal=True
    )

    if gestante == "Progenitor A":

        progenitor_gestante = progenitor_a
        otro_progenitor = progenitor_b

    else:

        progenitor_gestante = progenitor_b
        otro_progenitor = progenitor_a

    meses_intento = st.slider(
        "Meses intentando concebir",
        min_value=1,
        max_value=60,
        value=12
    )

    mes_inicio = st.selectbox(
        "Mes en que comienzan los intentos",
        list(range(1, 13)),
        format_func=lambda m: MESES[m - 1]
    )

    st.caption(
        "Los humanoides tienen ciclos mensuales. "
        "Los ferales tienen una temporada de celo invernal. "
        "Los de ultratumba tienen ciclos trimestrales. "
        "Los marinos tienen una temporada anual."
    )

    st.divider()

    # ==============================================
    # 3. EFECTOS ESPECIALES
    # ==============================================

    st.header("3. Efectos especiales")

    efecto = st.selectbox(
        "Efecto activo",
        [
            "Ninguno",
            "Efecto arcano",
            "Efecto de linaje"
        ]
    )

    raza_favorecida = None

    if efecto == "Efecto arcano":

        st.info(
            "Multiplica la probabilidad de concepción "
            "entre ×1.30 y ×1.50. No modifica la herencia racial."
        )

    elif efecto == "Efecto de linaje":

        st.info(
            "Multiplica la probabilidad de concepción "
            "entre ×2.00 y ×2.50 y favorece un linaje "
            "con una distribución 90/10."
        )

        raza_favorecida = st.selectbox(
            "Linaje favorecido",
            [
                progenitor_a["raza"],
                progenitor_b["raza"]
            ]
        )

    st.divider()

    semilla = st.number_input(
        "Semilla aleatoria (0 = aleatoria)",
        min_value=0,
        max_value=999999999,
        value=0
    )

    st.caption(
        "Una semilla distinta de cero permite repetir "
        "una simulación con los mismos parámetros."
    )

    # ==============================================
    # 4. EJECUTAR SIMULACIÓN
    # ==============================================

    st.header("4. Simulación")

    if st.button(
        "Intentar concepción",
        type="primary",
        use_container_width=True
    ):

        rng = random.Random(
            None if semilla == 0 else int(semilla)
        )

        resultado = calcular_concepcion(
            progenitor_gestante["categoria"],
            otro_progenitor["categoria"],
            progenitor_gestante["edad"],
            meses_intento,
            mes_inicio,
            efecto,
            rng
        )

        registro = {
            "progenitor_a": dict(progenitor_a),
            "progenitor_b": dict(progenitor_b),
            "gestante": progenitor_gestante["nombre"],
            "efecto": efecto,
            "semilla": int(semilla),
            "mes_inicio": mes_inicio,
            "concebido": resultado["concebido"],
            "mes": resultado["mes"],
            "mes_calendario": resultado["mes_calendario"],
            "probabilidad": resultado["probabilidad"],
            "multiplicador": resultado["multiplicador"],
            "oportunidades": resultado["oportunidades"],
            "identicos": False,
            "bebes": []
        }

        if resultado["concebido"]:

            cantidad, identicos = calcular_numero_bebes(
                progenitor_gestante["categoria"],
                progenitor_a["raza"],
                progenitor_b["raza"],
                rng
            )

            bebes = generar_hermanos(
                cantidad,
                identicos,
                progenitor_a["raza"],
                progenitor_b["raza"],
                efecto,
                raza_favorecida,
                rng
            )

            registro["bebes"] = bebes
            registro["identicos"] = identicos

        if "historial" not in st.session_state:
            st.session_state.historial = []

        registro["numero"] = len(
            st.session_state.historial
        ) + 1

        st.session_state.historial.append(registro)

        st.session_state["registro_seleccionado"] = (
            registro["numero"] - 1
        )
