import streamlit as st

from modules.configuracion import MESES
from modules.tarjetas import mostrar_tarjeta_compartible
from modules.apariencia import obtener_colores_tema


def mostrar_aviso_concepcion():
    """Muestra un aviso de concepción adaptado a la paleta."""

    colores = obtener_colores_tema()

    st.markdown(
        f"""
        <div style="
            background-color: {colores['superficie_secundaria']};
            color: {colores['texto']};
            border: 1px solid {colores['borde']};
            border-left: 5px solid {colores['principal']};
            border-radius: 12px;
            padding: 16px 20px;
            margin: 12px 0 18px 0;
            box-shadow: none;
        ">
            <span style="
                color: {colores['texto']};
                font-weight: 500;
            ">
                ¡Ocurrió la concepción!
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )


def mostrar_resultado(registro):
    if not registro["concebido"]:
        if registro.get("modo_manual"):
            st.warning(
                "La simulación se configuró manualmente: "
                "no hubo concepción."
            )
        else:
            st.error("No ocurrió la concepción.")

            st.write(
                f"**Mes en que comenzaron los intentos:** "
                f"{MESES[registro['mes_inicio'] - 1]}"
            )

            st.write(
                f"**Probabilidad por oportunidad:** "
                f"{registro['probabilidad'] * 100:.2f}%"
            )

            st.write(
                f"**Oportunidades reproductivas disponibles:** "
                f"{registro['oportunidades']}"
            )

        return

    tipo_cria = registro.get("tipo_cria", "bebés")
    es_huevos = tipo_cria == "huevos"
    cantidad = len(registro["bebes"])

    mostrar_aviso_concepcion()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Mes de concepción",
        MESES[registro["mes_calendario"] - 1]
    )

    col2.metric(
        "Huevos puestos" if es_huevos else "Cantidad de bebés",
        cantidad
    )

    if registro.get("modo_manual"):
        col3.metric(
            "Tipo de simulación",
            "Manual"
        )
    else:
        col3.metric(
            "Probabilidad por oportunidad",
            f"{registro['probabilidad'] * 100:.2f}%"
        )

    if registro.get("modo_manual"):
        st.info(
            "Este resultado fue configurado manualmente."
        )
    else:
        st.write(
            f"**Mes en que comenzaron los intentos:** "
            f"{MESES[registro['mes_inicio'] - 1]}"
        )

        st.write(
            f"**Mes transcurrido desde el inicio:** "
            f"{registro['mes']}"
        )

        st.write(
            f"**Multiplicador del efecto:** "
            f"×{registro['multiplicador']:.2f}"
        )

    if not es_huevos:
        if registro.get("identicos"):
            st.info(
                "Se generó un par de gemelos idénticos."
            )
        elif cantidad == 2:
            st.info(
                "Se generaron mellizos."
            )

    st.divider()

    st.subheader(
        "Huevos puestos" if es_huevos else "Descendencia"
    )

    for i, bebe in enumerate(registro["bebes"], start=1):
        etiqueta = "Huevo" if es_huevos else "Bebé"

        with st.expander(
            f"{etiqueta} {i}: {bebe['sexo']} — {bebe['raza']}",
            expanded=True
        ):
            st.write(
                f"**Sexo:** {bebe['sexo']}"
            )

            st.write(
                f"**Raza principal:** {bebe['raza']}"
            )

            st.markdown(
                "**Composición genética de linajes:**"
            )

            for linaje, porcentaje in bebe.get(
                "composicion_linajes", {}
            ).items():
                st.write(
                    f"- {linaje}: {porcentaje:.2f}%"
                )

            st.markdown(
                "**Composición genética de razas:**"
            )

            for raza, porcentaje in bebe.get(
                "composicion", {}
            ).items():
                st.write(
                    f"- {raza}: {porcentaje:.2f}%"
                )

            st.markdown(
                "**Habilidades heredadas:**"
            )

            for habilidad in bebe["habilidades"]:
                st.write(f"- {habilidad}")


def mostrar_historial():
    st.divider()
    st.header("6. Historial de simulaciones")

    if "historial" not in st.session_state:
        st.session_state.historial = []

    historial = st.session_state.historial

    if not historial:
        st.caption(
            "Todavía no hay simulaciones guardadas. "
            "Los resultados aparecerán aquí."
        )
        return

    indices = list(range(len(historial)))

    def etiqueta_historial(indice):
        registro = historial[indice]

        nombre_a = registro["progenitor_a"]["nombre"]
        nombre_b = registro["progenitor_b"]["nombre"]

        if registro["concebido"]:
            cantidad = len(registro["bebes"])

            if registro.get("tipo_cria") == "huevos":
                resumen = (
                    f"{cantidad} huevo(s) — "
                    f"{MESES[registro['mes_calendario'] - 1]}"
                )
            else:
                resumen = (
                    f"{cantidad} bebé(s) — "
                    f"{MESES[registro['mes_calendario'] - 1]}"
                )
        else:
            resumen = "Sin concepción"

        modo = (
            "Admin"
            if registro.get("modo_manual")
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

    indice_guardado = max(
        0,
        min(indice_guardado, len(historial) - 1)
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

    progenitor_a = registro["progenitor_a"]
    progenitor_b = registro["progenitor_b"]

    st.write(
        f"**Progenitor A:** {progenitor_a['nombre']} "
        f"({progenitor_a['raza']})"
    )

    st.write(
        f"**Linaje A:** {progenitor_a['categoria']}"
    )

    if progenitor_a.get("categoria") == "Linaje mixto":
        for linaje, porcentaje in progenitor_a.get(
            "composicion_linajes", {}
        ).items():
            st.write(
                f"- {linaje}: {porcentaje:.2f}%"
            )

    st.write(
        f"**Progenitor B:** {progenitor_b['nombre']} "
        f"({progenitor_b['raza']})"
    )

    st.write(
        f"**Linaje B:** {progenitor_b['categoria']}"
    )

    if progenitor_b.get("categoria") == "Linaje mixto":
        for linaje, porcentaje in progenitor_b.get(
            "composicion_linajes", {}
        ).items():
            st.write(
                f"- {linaje}: {porcentaje:.2f}%"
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


def mostrar_notas():
    with st.expander("Notas sobre las probabilidades"):
        st.markdown("""
        **Humanoides**

        Se utiliza una curva de fertilidad por edad y una distribución
        de descendencia inspirada en frecuencias humanas aproximadas.

        **Ferales**

        El linaje feral se divide en caninos, felinos, lagomorfos,
        otros mamíferos, aves y reptiles.

        **Aves**

        La cantidad representa huevos puestos. Cada huevo se considera
        una cría que eclosionará y recibe su propio sexo.

        **Reptiles**

        Se pueden seleccionar perfiles pequeños, serpentinos y grandes.
        La cantidad representa huevos puestos y cada huevo recibe su
        propio sexo.

        **Linaje dracónico**

        Es independiente del linaje reptil y utiliza una distribución
        propia de descendencia.

        **Linaje mixto**

        Los porcentajes representan la composición genética del personaje.
        En modo automático se distribuyen por partes iguales; en modo
        manual deben sumar 100%.

        **Herencia**

        Cada progenitor aporta la mitad de la composición genética
        de la descendencia. Las habilidades se seleccionan según
        las razas heredadas.

        **Modo Admin**

        Permite establecer manualmente si ocurrió la concepción
        y modificar la cantidad de descendientes.
        """)
