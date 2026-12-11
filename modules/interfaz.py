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
    obtener_distribucion_bebes,
    generar_hermanos
)


def crear_progenitor(columna, letra):
    """Muestra y devuelve la configuración de un progenitor."""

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

        raza = st.selectbox(
            "Raza",
            RAZAS_POR_CATEGORIA[categoria],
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


def _guardar_registro(registro):
    """Guarda cualquier simulación en el historial compartido."""

    if "historial" not in st.session_state:
        st.session_state.historial = []

    registro["numero"] = len(st.session_state.historial) + 1
    st.session_state.historial.append(registro)
    st.session_state["registro_seleccionado"] = registro["numero"] - 1

    if registro.get("modo_manual"):
        st.session_state["admin_ultimo_registro"] = registro


def mostrar_interfaz():
    admin_activo = st.session_state.get("admin_activo", False)

    st.header("Configuración de progenitores")
    col_a, col_b = st.columns(2)
    progenitor_a = crear_progenitor(col_a, "A")
    progenitor_b = crear_progenitor(col_b, "B")

    st.divider()
    st.header("Configuración reproductiva")

    gestante = st.radio(
        "¿Qué progenitor llevará el embarazo?",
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

    if admin_activo:
        hubo_concepcion = st.radio(
            "¿Concibieron?",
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
            "Los humanoides tienen ciclos mensuales. "
            "Los ferales tienen una temporada de celo invernal. "
            "Los de ultratumba tienen ciclos trimestrales. "
            "Los marinos tienen una temporada anual."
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
            "Multiplica la probabilidad de concepción entre ×1.30 y ×1.50. "
            "No modifica la herencia racial."
        )
    elif efecto == "Efecto de linaje":
        st.info(
            "Multiplica la probabilidad de concepción entre ×2.00 y ×2.50 "
            "y favorece un linaje con una distribución 90/10."
        )
        razas_favorables = list(dict.fromkeys([
            progenitor_a["raza"],
            progenitor_b["raza"]
        ]))
        raza_favorecida = st.selectbox(
            "Linaje favorecido",
            razas_favorables,
            key="raza_favorecida"
        )

    cantidad_admin = None
    if admin_activo:
        st.markdown("**Cantidad de bebés**")
        tipo_cantidad = st.radio(
            "¿Cuántos bebés quieres?",
            ["Aleatorio", "Elegir cantidad"],
            horizontal=True,
            key="admin_tipo_cantidad"
        )

        probabilidades_admin = None

        if tipo_cantidad == "Aleatorio":
            st.caption(
                "Por defecto se utilizarán las probabilidades establecidas "
                "para la combinación de linajes y el linaje de quien gesta."
            )

            modificar_probabilidades = st.checkbox(
                "Modificar probabilidades de cantidad",
                key="admin_modificar_probabilidades"
            )

            if modificar_probabilidades:
                distribucion_base = obtener_distribucion_bebes(
                    progenitor_a["categoria"],
                    progenitor_b["categoria"],
                    progenitor_gestante["categoria"]
                )

                st.caption(
                    "Indica qué porcentaje de probabilidad quieres asignar "
                    "a cada cantidad. La suma debe ser exactamente 100%."
                )

                probabilidades_admin = {}
                columnas_probabilidades = st.columns(4)

                for numero in range(1, 21):
                    categorias_combinacion = sorted([
                        progenitor_a["categoria"],
                        progenitor_b["categoria"]
                    ])
                    clave = (
                        f"admin_probabilidad_bebes_"
                        f"{categorias_combinacion[0]}_"
                        f"{categorias_combinacion[1]}_"
                        f"{progenitor_gestante['categoria']}_{numero}"
                    )

                    if clave not in st.session_state:
                        st.session_state[clave] = float(
                            distribucion_base.get(numero, 0.0)
                        )

                    with columnas_probabilidades[(numero - 1) % 4]:
                        probabilidades_admin[numero] = st.number_input(
                            f"{numero} bebé{'s' if numero != 1 else ''} (%)",
                            min_value=0.0,
                            max_value=100.0,
                            step=0.1,
                            key=clave
                        )

                total_probabilidades = sum(probabilidades_admin.values())
                st.write(
                    f"**Total asignado: {total_probabilidades:.1f}%**"
                )

                if abs(total_probabilidades - 100.0) > 0.05:
                    st.warning(
                        "Ajusta los porcentajes para que sumen 100% "
                        "antes de generar la simulación."
                    )
        else:
            cantidad_admin = st.number_input(
                "Cantidad de bebés",
                min_value=1,
                max_value=20,
                value=1,
                step=1,
                key="admin_cantidad_bebes"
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
        "Una semilla distinta de cero permite repetir una simulación "
        "con los mismos parámetros aleatorios."
    )

    st.divider()
    st.header("Simulación")

    texto_boton = "Generar simulación Admin" if admin_activo else "Intentar concepción"

    if st.button(
        texto_boton,
        type="primary",
        use_container_width=True,
        key="ejecutar_simulacion"
    ):
        rng = random.Random(None if semilla == 0 else int(semilla))

        if admin_activo:
            concebido = hubo_concepcion == "Sí"
            if concebido:
                if tipo_cantidad == "Aleatorio":
                    if probabilidades_admin is not None:
                        total_probabilidades = sum(
                            probabilidades_admin.values()
                        )
                        if abs(total_probabilidades - 100.0) > 0.05:
                            st.error(
                                "No se generó la simulación: las "
                                "probabilidades deben sumar 100%."
                            )
                            st.stop()

                    cantidad, identicos = calcular_numero_bebes(
                        progenitor_a["categoria"],
                        progenitor_b["categoria"],
                        progenitor_gestante["categoria"],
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
                progenitor_gestante["categoria"],
                otro_progenitor["categoria"],
                progenitor_gestante["edad"],
                meses_intento,
                mes_inicio,
                efecto,
                rng
            )
            modo_manual = False
            cantidad = None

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
            "modo_manual": modo_manual
        }

        if resultado["concebido"]:
            if not admin_activo:
                cantidad, identicos = calcular_numero_bebes(
                    progenitor_a["categoria"],
                    progenitor_b["categoria"],
                    progenitor_gestante["categoria"],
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

        _guardar_registro(registro)
        st.rerun()
