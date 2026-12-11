import random
import streamlit as st

from modules.configuracion import (
    MESES,
    CATEGORIAS,
    RAZAS_POR_CATEGORIA
)

from modules.bebes import generar_bebes_admin


def mostrar_modo_admin():

    st.divider()
    st.header("5. Modo Admin")

    if "admin_activo" not in st.session_state:
        st.session_state.admin_activo = False

    if not st.session_state.admin_activo:

        with st.expander("Acceso de administrador"):

            codigo_admin = st.text_input(
                "Código de administrador",
                type="password",
                key="codigo_admin"
            )

            if st.button("Desbloquear Admin"):

                if codigo_admin == "010204":
                    st.session_state.admin_activo = True
                    st.rerun()

                else:
                    st.error("Código incorrecto.")

    else:

        st.success("Modo Admin desbloqueado.")

        if st.button("Bloquear Admin"):
            st.session_state.admin_activo = False
            st.rerun()

        st.subheader("Simulación manual")

        hubo_concepcion = st.radio(
            "¿Hubo concepción?",
            ["Sí", "No"],
            horizontal=True,
            key="admin_concepcion"
        )

        # ==========================================
        # PROGENITOR A
        # ==========================================

        st.markdown("### Progenitor A")

        admin_nombre_a = st.text_input(
            "Nombre del progenitor A",
            value="Personaje A",
            key="admin_nombre_a"
        )

        admin_categoria_a = st.selectbox(
            "Linaje del progenitor A",
            CATEGORIAS,
            key="admin_categoria_a"
        )

        admin_raza_a = st.selectbox(
            "Raza del progenitor A",
            RAZAS_POR_CATEGORIA[admin_categoria_a],
            key="admin_raza_a"
        )

        if admin_raza_a == "Otra":

            admin_raza_a = st.text_input(
                "Especifica la raza del progenitor A",
                key="admin_otra_a"
            ) or "Otra"

        # ==========================================
        # PROGENITOR B
        # ==========================================

        st.markdown("### Progenitor B")

        admin_nombre_b = st.text_input(
            "Nombre del progenitor B",
            value="Personaje B",
            key="admin_nombre_b"
        )

        admin_categoria_b = st.selectbox(
            "Linaje del progenitor B",
            CATEGORIAS,
            key="admin_categoria_b"
        )

        admin_raza_b = st.selectbox(
            "Raza del progenitor B",
            RAZAS_POR_CATEGORIA[admin_categoria_b],
            key="admin_raza_b"
        )

        if admin_raza_b == "Otra":

            admin_raza_b = st.text_input(
                "Especifica la raza del progenitor B",
                key="admin_otra_b"
            ) or "Otra"

        # ==========================================
        # DESCENDENCIA
        # ==========================================

        if hubo_concepcion == "Sí":

            st.markdown("### Descendencia")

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

        # ==========================================
        # GENERAR SIMULACIÓN ADMIN
        # ==========================================

        if st.button(
            "Generar simulación Admin",
            type="primary",
            use_container_width=True
        ):

            rng_admin = random.Random()

            registro_admin = {
                "progenitor_a": {
                    "nombre": admin_nombre_a,
                    "edad": 25,
                    "categoria": admin_categoria_a,
                    "raza": admin_raza_a
                },

                "progenitor_b": {
                    "nombre": admin_nombre_b,
                    "edad": 25,
                    "categoria": admin_categoria_b,
                    "raza": admin_raza_b
                },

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
                    int(cantidad_admin),
                    admin_raza_a,
                    admin_raza_b,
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

            st.success(
                "¡Simulación Admin generada y guardada en el historial!"
            )

            st.rerun()
