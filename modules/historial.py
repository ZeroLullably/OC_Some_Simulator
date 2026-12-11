import streamlit as st

from modules.configuracion import MESES
from modules.tarjetas import mostrar_tarjeta_compartible


def mostrar_resultado(registro):

    if not registro["concebido"]:

        if registro.get("modo_manual"):
            st.warning(
                "Concepción establecida manualmente: "
                "no hubo embarazo."
            )
        else:
            st.error("No ocurrió la concepción.")

            st.write(
                f"**Mes en que comenzaron los intentos:** "
                f"{MESES[registro['mes_inicio'] - 1]}"
            )

            st.write(
                f"Probabilidad por oportunidad: "
                f"{registro['probabilidad'] * 100:.2f}%"
            )

            st.write(
                f"Oportunidades reproductivas disponibles: "
                f"{registro['oportunidades']}"
            )

        return

    st.success("¡Ocurrió la concepción!")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Mes de concepción",
        MESES[registro["mes_calendario"] - 1]
    )

    col2.metric(
        "Cantidad de bebés",
        len(registro["bebes"])
    )

    if registro.get("modo_manual"):
        col3.metric("Tipo de simulación", "Manual")
    else:
        col3.metric(
            "Probabilidad por oportunidad",
            f"{registro['probabilidad'] * 100:.2f}%"
        )

    if registro.get("modo_manual"):

        st.info("Este resultado fue configurado manualmente.")

    else:

        st.write(
            f"**Mes en que comenzaron los intentos:** "
            f"{MESES[registro['mes_inicio'] - 1]}"
        )

        st.write(
            f"Mes transcurrido desde el inicio: {registro['mes']}."
        )

        st.write(
            f"Multiplicador del efecto: "
            f"×{registro['multiplicador']:.2f}"
        )

    if registro.get("identicos"):
        st.info("Se generó un par de gemelos idénticos.")

    elif len(registro["bebes"]) == 2:
        st.info("Se generaron mellizos.")

    st.divider()
    st.subheader("Descendencia")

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


def mostrar_historial():

    st.divider()
    st.header("6. Historial de simulaciones")

    if "historial" not in st.session_state:
        st.session_state.historial = []

    historial = st.session_state.historial

    if historial:

        indices = list(range(len(historial)))

        def etiqueta_historial(indice):

            r = historial[indice]

            nombre_a = r["progenitor_a"]["nombre"]
            nombre_b = r["progenitor_b"]["nombre"]

            if r["concebido"]:

                resumen = (
                    f"{len(r['bebes'])} bebé(s) — "
                    f"{MESES[r['mes_calendario'] - 1]}"
                )

            else:
                resumen = "Sin concepción"

            modo = (
                "Admin"
                if r.get("modo_manual")
                else "Normal"
            )

            return (
                f"Simulación {indice + 1} | "
                f"{modo} | "
                f"{nombre_a} + {nombre_b} | "
                f"{resumen}"
            )

        indice_guardado = st.session_state.get(
            "registro_seleccionado",
            len(historial) - 1
        )

        indice_guardado = min(
            indice_guardado,
            len(historial) - 1
        )

        seleccionado = st.selectbox(
            "Selecciona una simulación anterior para consultar sus resultados",
            indices,
            index=indice_guardado,
            format_func=etiqueta_historial
        )

        st.session_state["registro_seleccionado"] = seleccionado

        registro = historial[seleccionado]

        st.subheader(
            f"Resultado de la simulación {seleccionado + 1}"
        )

        st.write(
            f"**Progenitor A:** "
            f"{registro['progenitor_a']['nombre']} "
            f"({registro['progenitor_a']['raza']})"
        )

        st.write(
            f"**Linaje A:** "
            f"{registro['progenitor_a']['categoria']}"
        )

        st.write(
            f"**Progenitor B:** "
            f"{registro['progenitor_b']['nombre']} "
            f"({registro['progenitor_b']['raza']})"
        )

        st.write(
            f"**Linaje B:** "
            f"{registro['progenitor_b']['categoria']}"
        )

        st.write(
            f"**Progenitor gestante:** {registro['gestante']}"
        )

        tipo = (
            "Manual (Admin)"
            if registro.get("modo_manual")
            else "Normal"
        )

        st.write(f"**Tipo de simulación:** {tipo}")
        st.write(f"**Efecto:** {registro['efecto']}")

        mostrar_resultado(registro)

        st.divider()
        st.subheader("Tarjeta de nacimiento")

        st.caption(
            "Copia la tarjeta como imagen PNG. "
            "Si el navegador no permite copiarla, "
            "se descargará automáticamente."
        )

        mostrar_tarjeta_compartible(registro)

        if st.button("Borrar todo el historial"):

            st.session_state.historial = []

            if "registro_seleccionado" in st.session_state:
                del st.session_state["registro_seleccionado"]

            st.rerun()

    else:

        st.caption(
            "Todavía no hay simulaciones guardadas. "
            "Los resultados aparecerán aquí."
        )


def mostrar_notas():

    with st.expander("Notas sobre las probabilidades"):

        st.markdown("""
        **Humanoides**

        La curva de fertilidad por edad es una aproximación
        de modelado basada en referencias humanas.

        **Ferales**

        El perfil feral es ficticio. La temporada principal
        de celo se representa en invierno.

        Las parejas de lobos tienen una distribución especial
        de camadas: 20% un cachorro, 45% dos y 35% tres.

        **Ultratumba**

        Se utiliza un ciclo cada tres meses y una probabilidad
        reducida por oportunidad.

        **Marinos**

        Se utiliza un perfil inspirado en mamíferos marinos,
        especialmente cetáceos: temporada anual y predominio
        de una sola cría. La probabilidad del 30% es un
        parámetro narrativo de referencia.

        **Herencia**

        Los porcentajes raciales son herramientas narrativas.
        La raza principal expresa sus habilidades habituales.
        El linaje secundario puede expresar uno o dos rasgos
        o permanecer latente.

        **Modo Admin**

        Permite establecer manualmente la concepción y la
        cantidad de descendientes. Los rasgos de los bebés
        continúan generándose aleatoriamente.
        """)
