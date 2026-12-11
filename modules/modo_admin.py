
import random
import streamlit as st

from modules.configuracion import (
    MESES,
    CATEGORIAS,
    RAZAS_POR_CATEGORIA
)

from modules.bebes import generar_bebes_admin
from modules.tarjetas import mostrar_tarjeta_compartible


def mostrar_progenitor_admin(letra):

    st.markdown(f"### Progenitor {letra}")

    nombre = st.text_input(
        f"Nombre del progenitor {letra}",
        value=f"Personaje {letra}",
        key=f"admin_nombre_{letra.lower()}"
    )

    categoria = st.selectbox(
        f"Linaje del progenitor {letra}",
        CATEGORIAS,
        key=f"admin_categoria_{letra.lower()}"
    )

    raza = st.selectbox(
        f"Raza del progenitor {letra}",
        RAZAS_POR_CATEGORIA[categoria],
        key=f"admin_raza_{letra.lower()}"
    )

    if raza == "Otra":

        raza = st.text_input(
            f"Especifica la raza del progenitor {letra}",
            key=f"admin_otra_{letra.lower()}"
        ).strip() or "Otra"

    return {
        "nombre": nombre,
        "edad": 25,
        "categoria": categoria,
        "raza": raza
    }


def mostrar_resultados_admin(registro):

    st.subheader("Resultado de la simulación")

    progenitor_a = registro["progenitor_a"]
    progenitor_b = registro["progenitor_b"]

    st.markdown(
        f"**{progenitor_a['nombre']}** "
        f"({progenitor_a['raza']}) + "
        f"**{progenitor_b['nombre']}** "
        f"({progenitor_b['raza']})"
    )

    if not registro["concebido"]:

        st.warning("No hubo concepción en esta simulación.")
        return

    st.success("¡La concepción fue confirmada!")

    st.write(
        f"**Mes de concepción:** "
        f"{MESES[registro['mes_calendario'] - 1]}"
    )

    st.write(
        f"**Cantidad de bebés:** {len(registro['bebes'])}"
    )

    if registro.get("identicos"):
        st.info("Se generó un par de gemelos idénticos.")

    elif len(registro["bebes"]) == 2:
        st.info("Se generaron mellizos.")

    st.divider()
    st.markdown("### Descendencia")

    for i, bebe in enumerate(registro["bebes"], start=1):

        with st.expander(
            f"Bebé {i}: {bebe['sexo']} — {bebe['raza']}",
            expanded=True
        ):

            st.write(f"**Sexo:** {bebe['sexo']}")
            st.write(f"**Raza principal:** {bebe['raza']}")

            st.markdown("**Composición de linaje:**")

            for raza, porcentaje in bebe["composicion"].items():
                st.write(f"- {raza}: {porcentaje:.0f}%")

            st.markdown("**Habilidades heredadas:**")

            for habilidad in bebe["habilidades"]:
                st.write(f"- {habilidad}")

    st.divider()
    st.markdown("### Tarjeta de nacimiento")

    st.caption(
        "Puedes copiar o descargar la tarjeta para compartir "
        "el resultado."
    )

    mostrar_tarjeta_compartible(registro)


def mostrar_modo_admin():

    # ==========================================
    # ACCESO ADMIN EN LA BARRA LATERAL
    # ==========================================

    if "admin_activo" not in st.session_state:
        st.session_state.admin_activo = False

    with st.sidebar:

        st.divider()
        st.subheader("Modo Admin")

        if not st.session_state.admin_activo:

            codigo_admin = st.text_input(
                "Código de administrador",
                type="password",
                key="codigo_admin"
            )

            if st.button(
                "Desbloquear Admin",
                use_container_width=True,
                key="desbloquear_admin"
            ):

                if codigo_admin == "010204":
                    st.session_state.admin_activo = True
                    st.rerun()

                else:
                    st.error("Código incorrecto.")

        else:

            st.success("Admin desbloqueado")

            if st.button(
                "Bloquear Admin",
                use_container_width=True,
                key="bloquear_admin"
            ):
                st.session_state.admin_activo = False
                st.rerun()

    # Si no está desbloqueado, no mostrar el panel.
    if not st.session_state.admin_activo:
        return

    # ==========================================
    # DISTRIBUCIÓN PRINCIPAL
    # ==========================================

    st.divider()
    st.header("Modo Admin")
    st.caption(
        "Configura manualmente una simulación y consulta "
        "los resultados en esta misma sección."
    )

    columna_configuracion, columna_resultados = st.columns(
        [0.9, 1.5],
        gap="large"
    )

    # ==========================================
    # COLUMNA IZQUIERDA: CONFIGURACIÓN
    # ==========================================

    with columna_configuracion:

        st.subheader("Configuración")

        st.markdown("### Concepción")

        hubo_concepcion = st.radio(
            "¿Hubo concepción?",
            ["Sí", "No"],
            horizontal=True,
            key="admin_concepcion"
        )

        st.divider()

        progenitor_a = mostrar_progenitor_admin("A")

        st.divider()

        progenitor_b = mostrar_progenitor_admin("B")

        st.divider()

        cantidad_admin = 1
        mes_admin = 1

        if hubo_concepcion == "Sí":

            st.markdown("### Descendencia")

            tipo_cantidad = st.radio(
                "Cantidad de bebés",
                ["Azar", "Manual"],
                horizontal=True,
                key="admin_tipo_cantidad"
            )

            if tipo_cantidad == "Azar":

                st.info(
                    "La cantidad se decidirá aleatoriamente "
                    "entre 1 y 20 bebés."
                )

            else:

                cantidad_admin = st.number_input(
                    "¿Cuántos bebés quieres generar?",
                    min_value=1,
                    max_value=20,
                    value=1,
                    step=1,
                    key="admin_cantidad"
                )

            mes_admin = st.selectbox(
                "Mes de concepción",
                list(range(1, 13)),
                format_func=lambda m: MESES[m - 1],
                key="admin_mes"
            )

        st.divider()

        if st.button(
            "Generar simulación Admin",
            type="primary",
            use_container_width=True,
            key="generar_simulacion_admin"
        ):

            rng_admin = random.Random()

            if hubo_concepcion == "Sí":

                if tipo_cantidad == "Azar":
                    cantidad_final = rng_admin.randint(1, 20)
                else:
                    cantidad_final = int(cantidad_admin)

            else:
                cantidad_final = 0

            registro_admin = {
                "progenitor_a": dict(progenitor_a),
                "progenitor_b": dict(progenitor_b),

                "gestante": "Configuración manual",
                "efecto": "Ninguno",
                "semilla": 0,
                "mes_inicio": 1,

                "concebido": hubo_concepcion == "Sí",

                "mes": 1 if hubo_concepcion == "Sí" else None,

                "mes_calendario": (
                    mes_admin if hubo_concepcion == "Sí" else None
                ),

                "probabilidad": None,
                "multiplicador": None,
                "oportunidades": 0,

                "identicos": False,
                "bebes": [],

                "modo_manual": True
            }

            if hubo_concepcion == "Sí":

                registro_admin["bebes"] = generar_bebes_admin(
                    cantidad_final,
                    progenitor_a["raza"],
                    progenitor_b["raza"],
                    rng_admin
                )

            if "historial" not in st.session_state:
                st.session_state.historial = []

            registro_admin["numero"] = (
                len(st.session_state.historial) + 1
            )

            st.session_state.historial.append(registro_admin)

            st.session_state["registro_seleccionado"] = (
                registro_admin["numero"] - 1
            )

            st.session_state["admin_ultimo_registro"] = registro_admin

            st.rerun()

    # ==========================================
    # COLUMNA DERECHA: RESULTADOS
    # ==========================================

    with columna_resultados:

        st.subheader("Resultados")

        registro = st.session_state.get("admin_ultimo_registro")

        if registro is None:

            st.info(
                "Los resultados de tu simulación aparecerán aquí "
                "cuando presiones «Generar simulación Admin»."
            )

        else:

            mostrar_resultados_admin(registro)
