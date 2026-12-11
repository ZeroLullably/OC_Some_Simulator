import streamlit as st


def mostrar_modo_admin():
    """Admin solo controla el desbloqueo; los controles están en interfaz.py."""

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
            st.success("Funciones Admin desbloqueadas")
            if st.button(
                "Bloquear Admin",
                use_container_width=True,
                key="bloquear_admin"
            ):
                st.session_state.admin_activo = False
                st.rerun()
