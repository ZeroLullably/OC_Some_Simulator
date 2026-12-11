
import streamlit as st
import pandas as pd
import random
import math
import copy

# =====================================================
# 1. CONFIGURACIÓN GENERAL
# =====================================================

st.set_page_config(
    page_title="OC Reproductive Simulator",
    page_icon="🧬",
    layout="wide"
)

st.title("OC Reproductive Simulator")
st.caption("Simulador fantástico de concepción, reproducción y herencia.")

# =====================================================
# 2. CATEGORÍAS Y RAZAS
# =====================================================

RAZAS_POR_CATEGORIA = {
    "Linaje humanoide": [
        "Humano",
        "Ángel",
        "Demonio",
        "Elfo",
        "Brujo",
        "Hada",
        "Otra"
    ],
    "Linaje feral": [
        "Lobo",
        "Zorro",
        "Kitsune",
        "Otra"
    ],
    "Linaje de ultratumba": [
        "Vampiro",
        "Fantasma",
        "No muerto",
        "Otra"
    ],
    "Linaje marino": [
        "Sirena",
        "Tritón",
        "Otra"
    ]
}

CATEGORIAS = list(RAZAS_POR_CATEGORIA.keys())

# Multiplicadores ficticios de fertilidad por categoría.
# Se combinan mediante una media geométrica.

MODIFICADORES_CATEGORIA = {
    "Linaje humanoide": 1.00,
    "Linaje feral": 1.30,
    "Linaje de ultratumba": 0.50,
    "Linaje marino": 1.00
}

# =====================================================
# 3. HABILIDADES RACIALES
# =====================================================

HABILIDADES = {
    "Humano": [
        "Fisiología humana",
        "Adaptabilidad"
    ],
    "Vampiro": [
        "No aparece en espejos",
        "Visión nocturna",
        "Sensibilidad a la luz solar",
        "Transformación en murciélago"
    ],
    "Lobo": [
        "Transformación voluntaria",
        "Olfato sensible",
        "Oído sensible",
        "Instintos lupinos",
        "Posible descontrol durante la luna llena"
    ],
    "Zorro": [
        "Agilidad elevada",
        "Oído y olfato desarrollados",
        "Instintos de zorro"
    ],
    "Kitsune": [
        "Transformación",
        "Magia espiritual",
        "Sentidos agudizados",
        "Posible manifestación de colas"
    ],
    "Brujo": [
        "Magia natural",
        "Sensibilidad a las energías mágicas"
    ],
    "Ángel": [
        "Alas",
        "Capacidad de curación",
        "Afinidad celestial"
    ],
    "Demonio": [
        "Cuernos",
        "Manipulación de emociones",
        "Afinidad demoníaca"
    ],
    "Elfo": [
        "Sentidos agudizados",
        "Afinidad con la naturaleza",
        "Longevidad"
    ],
    "Fantasma": [
        "Posesión de objetos",
        "Naturaleza espectral",
        "Intangibilidad potencial"
    ],
    "Hada": [
        "Alas",
        "Generación de polvo mágico",
        "Cambio de tamaño",
        "Comunicación con plantas y animales",
        "Capacidad de hacer crecer plantas"
    ],
    "Sirena": [
        "Respiración bajo el agua",
        "Adaptación al medio acuático",
        "Rasgos marinos"
    ],
    "Tritón": [
        "Respiración bajo el agua",
        "Adaptación al medio acuático",
        "Rasgos marinos"
    ],
    "No muerto": [
        "Fisiología no muerta",
        "Resistencia sobrenatural"
    ],
    "Otra": [
        "Rasgos personalizados por definir"
    ]
}

# =====================================================
# 4. PROBABILIDAD HUMANA POR EDAD
# =====================================================

def fertilidad_humana(edad):
    """
    Probabilidad aproximada de concepción por ciclo mensual.

    Son valores de modelado basados en referencias humanas.
    No representan una tabla clínica exacta para cada edad.
    """

    edades = [
        18, 20, 25, 30, 35, 40, 45, 48, 50
    ]

    probabilidades = [
        0.22, 0.22, 0.20, 0.20,
        0.12, 0.04, 0.01, 0.002, 0.0
    ]

    return max(
        0,
        min(0.22, float(
            __import__("numpy").interp(
                edad,
                edades,
                probabilidades
            )
        ))
    )


# =====================================================
# 5. CICLOS REPRODUCTIVOS
# =====================================================

def obtener_oportunidades(categoria, meses):
    """
    Devuelve los meses en los que existe una oportunidad
    reproductiva según la categoría.
    """

    if categoria == "Linaje humanoide":
        return list(range(1, meses + 1))

    elif categoria == "Linaje feral":
        # Una temporada principal de celo en invierno.
        # Se usa el primer mes de cada año como referencia.
        return [
            m for m in range(1, meses + 1)
            if (m - 1) % 12 == 0
        ]

    elif categoria == "Linaje de ultratumba":
        # Ciclos más largos: una oportunidad cada tres meses.
        return list(range(3, meses + 1, 3))

    elif categoria == "Linaje marino":
        # Perfil independiente de sirenas:
        # una temporada reproductiva anual.
        return [
            m for m in range(1, meses + 1)
            if (m - 1) % 12 == 3
        ]

    return []


def probabilidad_base(categoria, edad):
    """
    Probabilidad por oportunidad reproductiva.
    Los valores ferales, espectrales y marinos son ficticios.
    """

    if categoria == "Linaje humanoide":
        return fertilidad_humana(edad)

    if categoria == "Linaje feral":
        return 0.40

    if categoria == "Linaje de ultratumba":
        return 0.06

    if categoria == "Linaje marino":
        return 0.35

    return 0.0


# =====================================================
# 6. EFECTOS ESPECIALES
# =====================================================

def calcular_efecto(tipo, rng):
    if tipo == "Efecto arcano":
        return rng.uniform(1.30, 1.50)

    if tipo == "Efecto de linaje":
        return rng.uniform(2.00, 2.50)

    return 1.00


# =====================================================
# 7. CALCULAR CONCEPCIÓN
# =====================================================

def calcular_concepcion(
    categoria_gestante,
    categoria_otro,
    edad_gestante,
    meses_intento,
    efecto,
    rng
):
    oportunidades = obtener_oportunidades(
        categoria_gestante,
        meses_intento
    )

    if not oportunidades:
        return False, None, 0, 0

    modificador_a = MODIFICADORES_CATEGORIA[
        categoria_gestante
    ]

    modificador_b = MODIFICADORES_CATEGORIA[
        categoria_otro
    ]

    modificador_pareja = math.sqrt(
        modificador_a * modificador_b
    )

    multiplicador_efecto = calcular_efecto(
        efecto,
        rng
    )

    probabilidad = probabilidad_base(
        categoria_gestante,
        edad_gestante
    )

    probabilidad *= modificador_pareja
    probabilidad *= multiplicador_efecto

    probabilidad = min(probabilidad, 0.95)

    for mes in oportunidades:
        if rng.random() < probabilidad:
            return (
                True,
                mes,
                probabilidad,
                multiplicador_efecto
            )

    return (
        False,
        None,
        probabilidad,
        multiplicador_efecto
    )


# =====================================================
# 8. NÚMERO DE BEBÉS
# =====================================================

def calcular_numero_bebes(categoria, rng):
    """
    Probabilidades simplificadas por embarazo.
    Son parámetros narrativos ajustables.
    """

    prob_gemelos = 0.015
    prob_trillizos = 0.0008

    if categoria == "Linaje feral":
        prob_gemelos *= 1.8
        prob_trillizos *= 2.5

    elif categoria == "Linaje de ultratumba":
        prob_gemelos *= 0.6
        prob_trillizos *= 0.4

    elif categoria == "Linaje marino":
        prob_gemelos *= 1.0
        prob_trillizos *= 1.0

    prob_gemelos = min(prob_gemelos, 0.20)
    prob_trillizos = min(prob_trillizos, 0.05)

    if rng.random() < prob_trillizos:
        return 3, False

    if rng.random() < prob_gemelos:
        # Aproximación narrativa: una parte de los
        # embarazos gemelares serán de gemelos idénticos.
        identicos = rng.random() < 0.20
        return 2, identicos

    return 1, False


# =====================================================
# 9. HERENCIA RACIAL
# =====================================================

def calcular_composicion(
    raza_a,
    raza_b,
    efecto,
    raza_favorecida,
    rng
):
    if raza_a == raza_b:
        return {raza_a: 100.0}

    if efecto == "Efecto de linaje":
        if raza_favorecida == raza_a:
            return {
                raza_a: 90.0,
                raza_b: 10.0
            }

        return {
            raza_b: 90.0,
            raza_a: 10.0
        }

    return {
        raza_a: 50.0,
        raza_b: 50.0
    }


def elegir_raza_principal(composicion, rng):
    razas = list(composicion.keys())
    pesos = list(composicion.values())

    return rng.choices(
        razas,
        weights=pesos,
        k=1
    )[0]


# =====================================================
# 10. HERENCIA DE HABILIDADES
# =====================================================

def heredar_habilidades(
    raza_principal,
    composicion,
    rng
):
    habilidades_principales = HABILIDADES.get(
        raza_principal,
        ["Rasgos por definir"]
    )

    heredadas = list(habilidades_principales)

    otras_razas = [
        raza for raza in composicion
        if raza != raza_principal
    ]

    for raza_secundaria in otras_razas:
        porcentaje = composicion[raza_secundaria]

        habilidades_secundarias = HABILIDADES.get(
            raza_secundaria,
            []
        )

        if not habilidades_secundarias:
            continue

        # Un linaje secundario puede manifestar
        # una o dos habilidades.
        if porcentaje >= 40:
            cantidad = min(
                len(habilidades_secundarias),
                rng.randint(1, 2)
            )

            heredadas.extend(
                rng.sample(
                    habilidades_secundarias,
                    cantidad
                )
            )

        else:
            # Un linaje muy minoritario puede quedar
            # latente o expresar una característica.
            if rng.random() < 0.25:
                heredadas.append(
                    rng.choice(habilidades_secundarias)
                )

    return list(dict.fromkeys(heredadas))


# =====================================================
# 11. GENERAR BEBÉS
# =====================================================

def generar_bebe(
    raza_a,
    raza_b,
    efecto,
    raza_favorecida,
    rng
):
    sexo = rng.choices(
        ["Niño", "Niña"],
        weights=[51.2, 48.8],
        k=1
    )[0]

    composicion = calcular_composicion(
        raza_a,
        raza_b,
        efecto,
        raza_favorecida,
        rng
    )

    raza_principal = elegir_raza_principal(
        composicion,
        rng
    )

    habilidades = heredar_habilidades(
        raza_principal,
        composicion,
        rng
    )

    return {
        "sexo": sexo,
        "raza": raza_principal,
        "composicion": composicion,
        "habilidades": habilidades
    }


def generar_hermanos(
    cantidad,
    identicos,
    raza_a,
    raza_b,
    efecto,
    raza_favorecida,
    rng
):
    bebes = []

    if cantidad == 2 and identicos:
        # Los gemelos idénticos comparten sexo,
        # composición genética y habilidades.
        primero = generar_bebe(
            raza_a,
            raza_b,
            efecto,
            raza_favorecida,
            rng
        )

        bebes.append(primero)
        bebes.append(copy.deepcopy(primero))

    else:
        for _ in range(cantidad):
            bebes.append(
                generar_bebe(
                    raza_a,
                    raza_b,
                    efecto,
                    raza_favorecida,
                    rng
                )
            )

    return bebes


# =====================================================
# 12. INTERFAZ: PROGENITORES
# =====================================================

st.header("1. Configuración de los progenitores")

col_a, col_b = st.columns(2)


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

        razas_disponibles = RAZAS_POR_CATEGORIA[
            categoria
        ]

        raza = st.selectbox(
            "Raza disponible",
            razas_disponibles,
            key=f"raza_{letra}"
        )

        raza_personalizada = ""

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


progenitor_a = crear_progenitor(col_a, "A")
progenitor_b = crear_progenitor(col_b, "B")

st.divider()

# =====================================================
# 13. INTERFAZ: REPRODUCCIÓN
# =====================================================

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
    "¿Durante cuántos meses intentan concebir?",
    min_value=1,
    max_value=60,
    value=12
)

st.info(
    "Los ciclos humanoides son mensuales; "
    "los ferales tienen una temporada principal de celo "
    "en invierno; los de ultratumba son más largos; "
    "y las sirenas tienen una temporada marina independiente."
)

st.divider()

# =====================================================
# 14. INTERFAZ: EFECTOS
# =====================================================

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
        "El efecto arcano multiplica la probabilidad "
        "de concepción entre ×1.30 y ×1.50. "
        "No modifica los porcentajes raciales."
    )

elif efecto == "Efecto de linaje":
    st.info(
        "El efecto de linaje multiplica la probabilidad "
        "de concepción entre ×2.00 y ×2.50. "
        "Además, favorece una raza con herencia 90/10."
    )

    raza_favorecida = st.selectbox(
        "¿Qué linaje favorece el efecto?",
        [
            progenitor_a["raza"],
            progenitor_b["raza"]
        ]
    )

semilla = st.number_input(
    "Semilla aleatoria (0 = aleatoria)",
    min_value=0,
    max_value=999999999,
    value=0
)

st.divider()

# =====================================================
# 15. SIMULACIÓN
# =====================================================

st.header("4. Resultado")

if st.button(
    "Intentar concepción",
    type="primary",
    use_container_width=True
):

    rng = random.Random(
        None if semilla == 0 else int(semilla)
    )

    concibio, mes, probabilidad, multiplicador = (
        calcular_concepcion(
            progenitor_gestante["categoria"],
            otro_progenitor["categoria"],
            progenitor_gestante["edad"],
            meses_intento,
            efecto,
            rng
        )
    )

    if not concibio:

        st.error(
            "No ocurrió la concepción durante "
            "el período seleccionado."
        )

        st.write(
            "No hubo embarazo esta vez. "
            "Puedes volver a intentarlo con otra simulación."
        )

        st.caption(
            f"Probabilidad por oportunidad reproductiva: "
            f"{probabilidad * 100:.2f}%"
        )

    else:

        cantidad, identicos = calcular_numero_bebes(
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

        st.success("¡Ocurrió la concepción!")

        st.metric(
            "Mes de concepción",
            mes
        )

        st.metric(
            "Cantidad de bebés",
            cantidad
        )

        if identicos:
            st.info(
                "Se generó un par de gemelos idénticos."
            )
        elif cantidad == 2:
            st.info(
                "Se generaron mellizos."
            )

        st.write(
            f"Probabilidad por oportunidad: "
            f"{probabilidad * 100:.2f}%"
        )

        st.write(
            f"Multiplicador aplicado: ×{multiplicador:.2f}"
        )

        st.divider()
        st.subheader("Descendencia")

        for i, bebe in enumerate(bebes, start=1):

            with st.expander(
                f"Bebé {i} — {bebe['sexo']} — {bebe['raza']}",
                expanded=True
            ):

                st.markdown(
                    f"**Sexo:** {bebe['sexo']}"
                )

                st.markdown(
                    f"**Raza principal:** {bebe['raza']}"
                )

                st.markdown("**Composición de linaje:**")

                for raza, porcentaje in (
                    bebe["composicion"].items()
                ):
                    st.write(
                        f"- {raza}: {porcentaje:.0f}%"
                    )

                st.markdown("**Habilidades heredadas:**")

                for habilidad in bebe["habilidades"]:
                    st.write(f"- {habilidad}")

        # Guardar el resultado en el historial de sesión.
        if "historial" not in st.session_state:
            st.session_state.historial = []

        st.session_state.historial.append({
            "Progenitor A": progenitor_a["nombre"],
            "Progenitor B": progenitor_b["nombre"],
            "Mes de concepción": mes,
            "Número de bebés": cantidad,
            "Efecto": efecto
        })


# =====================================================
# 16. HISTORIAL
# =====================================================

st.divider()
st.header("5. Historial de simulaciones")

if "historial" not in st.session_state:
    st.session_state.historial = []

if st.session_state.historial:

    historial_df = pd.DataFrame(
        st.session_state.historial
    )

    st.dataframe(
        historial_df,
        use_container_width=True,
        hide_index=True
    )

    if st.button("Borrar historial"):
        st.session_state.historial = []
        st.rerun()

else:
    st.caption(
        "Todavía no hay simulaciones guardadas."
    )


# =====================================================
# 17. NOTAS
# =====================================================

with st.expander("Notas sobre las estadísticas"):

    st.markdown("""
    **Datos humanos aproximados**

    La fertilidad humanoide utiliza una curva mensual
    simplificada por edad. Se toma como referencia que
    la probabilidad por ciclo es cercana al 20% alrededor
    de los 30 años y cae por debajo del 5% alrededor
    de los 40 años.

    **Reglas fantásticas**

    Los perfiles feral, de ultratumba y marino son
    parámetros narrativos, no promedios zoológicos.

    El perfil marino representa una temporada reproductiva
    anual ficticia para sirenas y tritones. No existe una
    probabilidad universal aplicable a todos los peces.

    **Herencia**

    La composición racial es una herramienta narrativa.
    No equivale a porcentajes genéticos humanos reales.

    Los rasgos secundarios pueden quedar latentes o
    expresarse en una o dos habilidades.
    """)
