
import random
import streamlit as st

from modules.configuracion import (
    MESES,
    CATEGORIAS,
    CATEGORIAS_FERAL,
    DESCRIPCIONES_FERAL,
    SUBCATEGORIAS_REPTILES,
    LINAJES_MEZCLABLES,
    obtener_razas_de_linaje
)

from modules.reproduccion import calcular_concepcion

from modules.bebes import (
    calcular_numero_bebes,
    obtener_distribucion_bebes,
    generar_hermanos,
    es_oviparo
)


# --------------------------------------------------
# ESTILO DE SELECTORES
# --------------------------------------------------

def aplicar_estilo_selectores():
    """Da formato de tarjetas a los selectores de linaje y raza."""

    st.markdown(
        """
        <style>
        div[class*="st-key-linaje_"] [role="radiogroup"],
        div[class*="st-key-raza_"] [role="radiogroup"],
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"],
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] {
            display: grid !important;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.5rem 0.65rem;
        }

        div[class*="st-key-linaje_"] [role="radiogroup"] label,
        div[class*="st-key-raza_"] [role="radiogroup"] label,
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"] label,
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] label {
            display: flex;
            align-items: center;
            min-height: 2.65rem;
            padding: 0.5rem 0.7rem;
            border: 1px solid rgba(128, 128, 128, 0.22);
            border-radius: 0.7rem;
            background: rgba(128, 128, 128, 0.045);
            transition: background 0.15s ease, border-color 0.15s ease;
        }

        div[class*="st-key-linaje_"] [role="radiogroup"] label:hover,
        div[class*="st-key-raza_"] [role="radiogroup"] label:hover,
        div[class*="st-key-tipo_reptil_"] [role="radiogroup"] label:hover,
        div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] label:hover {
            border-color: var(--primary-color);
            background: rgba(128, 128, 128, 0.10);
        }

        @media (max-width: 520px) {
            div[class*="st-key-linaje_"] [role="radiogroup"],
            div[class*="st-key-raza_"] [role="radiogroup"],
            div[class*="st-key-tipo_reptil_"] [role="radiogroup"],
            div[class*="st-key-mixto_tipo_reptil_"] [role="radiogroup"] {
                grid-template-columns: 1fr;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# COMPOSICIÓN GENÉTICA MIXTA
# --------------------------------------------------

def configurar_composicion_mixta(letra, lineajes):
    st.markdown("**Composición genética**")

    modo = st.radio(
        "¿Cómo quieres distribuir los genes?",
        ["Automática", "Manual"],
        horizontal=True,
        key=f"modo_genetico_{letra}"
    )

    if modo == "Automática":
        porcentaje = 100.0 / len(lineajes)

        composicion = {
            linaje: porcentaje
            for linaje in lineajes
        }

        st.caption(
            "Los porcentajes se repartirán equitativamente "
            "entre los linajes seleccionados."
        )

    else:
        st.caption(
            "Los porcentajes deben sumar exactamente 100%."
        )

        composicion = {}
        columnas = st.columns(2)

        for i, linaje in enumerate(lineajes):
            with columnas[i % 2]:
                composicion[linaje] = st.number_input(
                    f"{linaje} (%)",
                    min_value=0.0,
                    max_value=100.0,
                    value=float(100.0 / len(lineajes)),
                    step=0.5,
                    key=f"genes_{letra}_{linaje}"
                )

        total = sum(composicion.values())

        st.write(f"**Total asignado: {total:.2f}%**")

        if abs(total - 100.0) > 0.01:
            st.warning(
                "Ajusta los porcentajes para que sumen 100%."
            )

    return composicion, modo


# --------------------------------------------------
# SELECTORES FERALES
# --------------------------------------------------

def seleccionar_categoria_feral(letra, mixta=False):
    """
    Muestra las categorías ferales en dos columnas,
    con opciones visualmente separadas.
    """

    clave = (
        f"mixto_feral_{letra}"
        if mixta else f"categoria_feral_{letra}"
    )

    st.markdown(
        """
        <style>
        .st-key-categoria_feral_A [role="radiogroup"],
        .st-key-categoria_feral_B [role="radiogroup"],
        .st-key-mixto_feral_A [role="radiogroup"],
        .st-key-mixto_feral_B [role="radiogroup"] {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.4rem 0.8rem;
        }

        .st-key-categoria_feral_A [role="radiogroup"] label,
        .st-key-categoria_feral_B [role="radiogroup"] label,
        .st-key-mixto_feral_A [role="radiogroup"] label,
        .st-key-mixto_feral_B [role="radiogroup"] label {
            align-items: center;
            min-height: 2.6rem;
            padding: 0.45rem 0.65rem;
            border: 1px solid rgba(128,128,128,0.22);
            border-radius: 0.65rem;
            background: rgba(128,128,128,0.045);
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    return st.radio(
        "Categoría feral",
        CATEGORIAS_FERAL,
        format_func=lambda x: "Cánido" if x == "Canino" else x,
        key=clave,
        label_visibility="visible"
    )


# --------------------------------------------------
# SELECCIÓN DE RAZA PERSONALIZADA
# --------------------------------------------------

def seleccionar_raza(
    linaje,
    letra,
    categoria_feral=None,
    subcategoria_reptil=None
):
    opciones = obtener_razas_de_linaje(
        linaje,
        categoria_feral,
        subcategoria_reptil
    )

    if not opciones:
        return "Otra"

    raza = st.radio(
        f"Raza de {linaje}",
        opciones,
        key=(
            f"raza_{letra}_{linaje}_"
            f"{categoria_feral}_{subcategoria_reptil}"
        ),
        label_visibility="visible"
    )

    opciones_personalizadas = [
        "Otra",
        "Otro cánido",
        "Otro felino",
        "Otro lagomorfo",
        "Otro mamífero",
        "Otra ave",
        "Otro reptil",
        "Otro reptil pequeño",
        "Otro reptil serpentino",
        "Otro reptil grande",
        "Otro dragón"
    ]

    if raza in opciones_personalizadas:
        personalizada = st.text_input(
            f"Especifica la raza ({linaje})",
            key=(
                f"raza_personalizada_{letra}_{linaje}_"
                f"{categoria_feral}_{subcategoria_reptil}"
            )
        )

        if personalizada.strip():
            return personalizada.strip()

    return raza


# --------------------------------------------------
# CONFIGURACIÓN DE UN PROGENITOR
# --------------------------------------------------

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

        categoria = st.radio(
            "Linaje",
            CATEGORIAS,
            key=f"linaje_{letra}",
            label_visibility="visible"
        )

        categoria_feral = None
        subcategoria_reptil = None
        composicion_linajes = {}
        razas_por_linaje = {}
        modo_genetico = None

        # ------------------------------------------
        # LINAJE FERAL
        # ------------------------------------------

        if categoria == "Linaje feral":
            categoria_feral = seleccionar_categoria_feral(letra)

            st.info(DESCRIPCIONES_FERAL[categoria_feral])

            if categoria_feral == "Reptiles":
                subcategoria_reptil = st.radio(
                    "Tipo de reptil",
                    SUBCATEGORIAS_REPTILES,
                    key=f"tipo_reptil_{letra}",
                    label_visibility="visible"
                )

            raza = seleccionar_raza(
                "Linaje feral",
                letra,
                categoria_feral,
                subcategoria_reptil
            )

            razas_por_linaje = {
                "Linaje feral": raza
            }

        # ------------------------------------------
        # LINAJE MIXTO
        # ------------------------------------------

        elif categoria == "Linaje mixto":
            st.info(
                "Selecciona los linajes que componen a este personaje."
            )

            cantidad_lineajes = st.number_input(
                "¿Cuántos linajes tiene?",
                min_value=2,
                max_value=len(LINAJES_MEZCLABLES),
                value=2,
                step=1,
                key=f"cantidad_lineajes_{letra}"
            )

            lineajes = st.multiselect(
                "Selecciona los linajes",
                LINAJES_MEZCLABLES,
                max_selections=int(cantidad_lineajes),
                key=f"lineajes_{letra}"
            )

            if len(lineajes) < cantidad_lineajes:
                st.warning(
                    f"Selecciona {cantidad_lineajes} linajes "
                    "para continuar."
                )

            if "Linaje feral" in lineajes:
                st.markdown("**Características del componente feral**")

                categoria_feral = seleccionar_categoria_feral(
                    letra,
                    mixta=True
                )

                st.info(DESCRIPCIONES_FERAL[categoria_feral])

                if categoria_feral == "Reptiles":
                    subcategoria_reptil = st.radio(
                        "Tipo de reptil",
                        SUBCATEGORIAS_REPTILES,
                        key=f"mixto_tipo_reptil_{letra}",
                        label_visibility="visible"
                    )

            if len(lineajes) == cantidad_lineajes:
                composicion_linajes, modo_genetico = (
                    configurar_composicion_mixta(
                        letra,
                        lineajes
                    )
                )

                st.markdown("**Razas que componen al personaje**")

                for linaje in lineajes:
                    if linaje == "Linaje feral":
                        raza_linaje = seleccionar_raza(
                            linaje,
                            letra,
                            categoria_feral,
                            subcategoria_reptil
                        )
                    else:
                        raza_linaje = seleccionar_raza(
                            linaje,
                            letra
                        )

                    razas_por_linaje[linaje] = raza_linaje

            raza = " / ".join(razas_por_linaje.values())

            if not raza:
                raza = "Linaje mixto"

        # ------------------------------------------
        # DEMÁS LINAJES
        # ------------------------------------------

        else:
            raza = seleccionar_raza(
                categoria,
                letra
            )

            razas_por_linaje = {
                categoria: raza
            }

        return {
            "nombre": nombre,
            "edad": int(edad),
            "categoria": categoria,
            "categoria_feral": categoria_feral,
            "subcategoria_reptil": subcategoria_reptil,
            "raza": raza,
            "razas_por_linaje": razas_por_linaje,
            "composicion_linajes": composicion_linajes,
            "modo_genetico": modo_genetico
        }


# --------------------------------------------------
# VALIDAR PROGENITORES
# --------------------------------------------------

def validar_progenitor(progenitor):
    if progenitor["categoria"] == "Linaje mixto":
        composicion = progenitor["composicion_linajes"]

        if len(composicion) < 2:
            return False, (
                f"{progenitor['nombre']}: selecciona al menos "
                "dos linajes."
            )

        if abs(sum(composicion.values()) - 100.0) > 0.01:
            return False, (
                f"{progenitor['nombre']}: la composición genética "
                "debe sumar 100%."
            )

        if len(progenitor["razas_por_linaje"]) != len(composicion):
            return False, (
                f"{progenitor['nombre']}: selecciona una raza "
                "para cada linaje."
            )

    return True, ""


# --------------------------------------------------
# GUARDAR EN HISTORIAL
# --------------------------------------------------

def guardar_registro(registro):
    if "historial" not in st.session_state:
        st.session_state.historial = []

    registro["numero"] = len(st.session_state.historial) + 1

    st.session_state.historial.append(registro)

    st.session_state["registro_seleccionado"] = (
        registro["numero"] - 1
    )

    if registro.get("modo_manual"):
        st.session_state["admin_ultimo_registro"] = registro


# --------------------------------------------------
# INTERFAZ PRINCIPAL
# --------------------------------------------------

def mostrar_interfaz():
    aplicar_estilo_selectores()

    admin_activo = st.session_state.get(
        "admin_activo",
        False
    )

    st.header("Configuración de progenitores")

    col_a, col_b = st.columns(2)

    progenitor_a = crear_progenitor(col_a, "A")
    progenitor_b = crear_progenitor(col_b, "B")

    st.divider()
    st.header("Configuración reproductiva")

    gestante = st.radio(
        "¿Qué progenitor llevará el embarazo o pondrá los huevos?",
        ["Progenitor A", "Progenitor B"],
        horizontal=True,
        key="gestante"
    )

    if gestante == "Progenitor A":
        progenitor_gestante = progenitor_a
        otro_progenitor = progenitor_b
    else:
        progenitor_gestante = progenitor_b
        otro_progenitor = progenitor_a

    # ------------------------------------------
    # ADMIN O SIMULACIÓN NORMAL
    # ------------------------------------------

    if admin_activo:
        hubo_concepcion = st.radio(
            "¿Ocurrió la concepción?",
            ["Sí", "No"],
            horizontal=True,
            key="admin_hubo_concepcion"
        )

        mes_inicio = st.selectbox(
            "Mes de concepción",
            list(range(1, 13)),
            format_func=lambda m: MESES[m - 1],
            key="admin_mes_concepcion"
        )

        meses_intento = None

    else:
        hubo_concepcion = None

        meses_intento = st.slider(
            "Meses intentando concebir",
            min_value=1,
            max_value=60,
            value=12,
            key="meses_intento"
        )

        mes_inicio = st.selectbox(
            "Mes en que comienzan los intentos",
            list(range(1, 13)),
            format_func=lambda m: MESES[m - 1],
            key="mes_inicio"
        )

        st.caption(
            "Los humanoides y dracónicos tienen ciclos mensuales. "
            "Los ferales tienen una temporada representada en enero. "
            "Los de ultratumba tienen ciclos trimestrales. "
            "Los marinos tienen una temporada anual en junio. "
            "En los linajes mixtos se utiliza el ciclo del linaje "
            "con mayor porcentaje; si hay empate, se elige al azar."
        )

    st.divider()
    st.header("Efectos especiales")

    efecto = st.selectbox(
        "Efecto activo",
        ["Ninguno", "Efecto arcano", "Efecto de linaje"],
        key="efecto"
    )

    raza_favorecida = None

    if efecto == "Efecto arcano":
        st.info(
            "Multiplica la probabilidad de concepción entre ×1.30 y ×1.50."
        )

    elif efecto == "Efecto de linaje":
        st.info(
            "Multiplica la probabilidad de concepción entre ×2.00 y ×2.50 "
            "y favorece una raza en la herencia."
        )

        razas_favorables = list(dict.fromkeys(
            list(progenitor_a["razas_por_linaje"].values())
            + list(progenitor_b["razas_por_linaje"].values())
        ))

        raza_favorecida = st.selectbox(
            "Raza favorecida",
            razas_favorables,
            key="raza_favorecida"
        )

    # ------------------------------------------
    # CANTIDAD EN MODO ADMIN
    # ------------------------------------------

    cantidad_admin = None
    probabilidades_admin = None
    tipo_cantidad = None

    if admin_activo:
        st.divider()
        st.subheader("Cantidad de bebés o huevos")

        tipo_cantidad = st.radio(
            "¿Cómo quieres determinar la cantidad?",
            ["Aleatorio", "Elegir cantidad"],
            horizontal=True,
            key="admin_tipo_cantidad"
        )

        if tipo_cantidad == "Aleatorio":
            modificar = st.checkbox(
                "Modificar probabilidades de cantidad",
                key="admin_modificar_probabilidades"
            )

            if modificar:
                distribucion_base = obtener_distribucion_bebes(
                    progenitor_a,
                    progenitor_b,
                    progenitor_gestante
                )

                st.caption(
                    "Las probabilidades deben sumar 100%. "
                    "Puedes asignar 0% a las cantidades que no quieras."
                )

                probabilidades_admin = {}
                columnas = st.columns(4)

                for numero in range(1, 31):
                    clave = f"admin_probabilidad_cantidad_{numero}"

                    if clave not in st.session_state:
                        st.session_state[clave] = float(
                            distribucion_base.get(numero, 0.0)
                        )

                    with columnas[(numero - 1) % 4]:
                        probabilidades_admin[numero] = st.number_input(
                            f"{numero} (%)",
                            min_value=0.0,
                            max_value=100.0,
                            step=0.1,
                            key=clave
                        )

                total = sum(probabilidades_admin.values())

                st.write(f"**Total asignado: {total:.1f}%**")

                if abs(total - 100.0) > 0.05:
                    st.warning(
                        "Las probabilidades deben sumar 100%."
                    )

        else:
            cantidad_admin = st.number_input(
                "Cantidad de bebés o huevos",
                min_value=1,
                max_value=30,
                value=1,
                step=1,
                key="admin_cantidad"
            )

    st.divider()

    semilla = st.number_input(
        "Semilla aleatoria (0 = aleatoria)",
        min_value=0,
        max_value=999999999,
        value=0,
        key="semilla"
    )

    st.caption(
        "Una semilla distinta de cero permite repetir "
        "una simulación con los mismos parámetros."
    )

    st.divider()
    st.header("Simulación")

    texto_boton = (
        "Generar simulación Admin"
        if admin_activo
        else "Intentar concepción"
    )

    if st.button(
        texto_boton,
        type="primary",
        use_container_width=True,
        key="ejecutar_simulacion"
    ):
        for progenitor in [progenitor_a, progenitor_b]:
            valido, mensaje = validar_progenitor(progenitor)

            if not valido:
                st.error(mensaje)
                st.stop()

        rng = random.Random(
            None if semilla == 0 else int(semilla)
        )

        # --------------------------------------
        # CONCEPCIÓN
        # --------------------------------------

        if admin_activo:
            concebido = hubo_concepcion == "Sí"

            if concebido:
                if tipo_cantidad == "Aleatorio":
                    if probabilidades_admin is not None:
                        total = sum(probabilidades_admin.values())

                        if abs(total - 100.0) > 0.05:
                            st.error(
                                "Las probabilidades deben sumar 100%."
                            )
                            st.stop()

                    cantidad, identicos = calcular_numero_bebes(
                        progenitor_a,
                        progenitor_b,
                        progenitor_gestante,
                        rng,
                        probabilidades=probabilidades_admin
                    )

                else:
                    cantidad = int(cantidad_admin)
                    identicos = False

                mes_calendario = mes_inicio

            else:
                cantidad = 0
                identicos = False
                mes_calendario = None

            resultado = {
                "concebido": concebido,
                "mes": 1 if concebido else None,
                "mes_calendario": mes_calendario,
                "probabilidad": None,
                "multiplicador": None,
                "oportunidades": 0
            }

            modo_manual = True

        else:
            resultado = calcular_concepcion(
                progenitor_gestante,
                otro_progenitor,
                progenitor_gestante["edad"],
                meses_intento,
                mes_inicio,
                efecto,
                rng
            )

            modo_manual = False
            cantidad = None
            identicos = False

        # --------------------------------------
        # REGISTRO
        # --------------------------------------

        oviparo = es_oviparo(progenitor_gestante)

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
            "bebes": [],
            "modo_manual": modo_manual,
            "tipo_cria": "huevos" if oviparo else "bebés",
            "cantidad_huevos": 0
        }

        # --------------------------------------
        # GENERAR DESCENDENCIA
        # --------------------------------------

        if resultado["concebido"]:
            if not admin_activo:
                cantidad, identicos = calcular_numero_bebes(
                    progenitor_a,
                    progenitor_b,
                    progenitor_gestante,
                    rng
                )

            bebes = generar_hermanos(
                cantidad,
                identicos,
                progenitor_a,
                progenitor_b,
                efecto,
                raza_favorecida,
                rng,
                oviparo
            )

            registro["bebes"] = bebes
            registro["identicos"] = identicos

            if oviparo:
                registro["cantidad_huevos"] = cantidad

        guardar_registro(registro)
        st.rerun()
