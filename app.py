
import streamlit as st
import streamlit.components.v1 as components
import random
import math
import html

# =====================================================
# 1. CONFIGURACIÓN
# =====================================================

st.set_page_config(
    page_title="OC some simulator",
    page_icon="🧬",
    layout="wide"
)

st.title("OC some simulator")
st.caption("Concepción, descendencia y herencia fantástica")

MESES = [
    "Enero", "Febrero", "Marzo", "Abril",
    "Mayo", "Junio", "Julio", "Agosto",
    "Septiembre", "Octubre", "Noviembre", "Diciembre"
]

# =====================================================
# 2. LINAJES Y RAZAS
# =====================================================

RAZAS_POR_CATEGORIA = {
    "Linaje humanoide": [
        "Humano", "Ángel", "Demonio", "Elfo",
        "Brujo", "Hada", "Otra"
    ],
    "Linaje feral": [
        "Lobo", "Zorro", "Kitsune", "Otra"
    ],
    "Linaje de ultratumba": [
        "Vampiro", "Fantasma", "No muerto", "Otra"
    ],
    "Linaje marino": [
        "Sirena", "Tritón", "Kelpie", "Otra"
    ]
}

CATEGORIAS = list(RAZAS_POR_CATEGORIA.keys())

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
        "Sensibilidad al sol",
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
    "Kelpie": [
        "Forma equina acuática",
        "Transformación entre forma equina y humanoide",
        "Afinidad con cuerpos de agua",
        "Velocidad en el agua"
    ],
    "No muerto": [
        "Fisiología no muerta",
        "Resistencia sobrenatural"
    ],
    "Otra": [
        "Rasgos personalizados por definir"
    ]
}


def obtener_habilidades(raza):
    return HABILIDADES.get(
        raza,
        ["Rasgos personalizados por definir"]
    )


# =====================================================
# 4. FERTILIDAD HUMANA
# =====================================================

def fertilidad_humana(edad):
    edades = [18, 20, 25, 30, 35, 40, 45, 48, 50]
    probabilidades = [
        0.22, 0.22, 0.20, 0.20,
        0.12, 0.04, 0.01, 0.002, 0.0
    ]

    if edad <= edades[0]:
        return probabilidades[0]

    if edad >= edades[-1]:
        return probabilidades[-1]

    for i in range(len(edades) - 1):
        if edades[i] <= edad <= edades[i + 1]:
            proporcion = (
                (edad - edades[i]) /
                (edades[i + 1] - edades[i])
            )

            return (
                probabilidades[i] +
                proporcion *
                (probabilidades[i + 1] - probabilidades[i])
            )

    return 0.0


# =====================================================
# 5. CICLOS REPRODUCTIVOS
# =====================================================

def obtener_oportunidades(categoria, meses, mes_inicio):
    oportunidades = []

    for i in range(meses):
        mes_calendario = ((mes_inicio - 1 + i) % 12) + 1

        if categoria == "Linaje humanoide":
            oportunidades.append(i + 1)

        elif categoria == "Linaje feral":
            if mes_calendario == 1:
                oportunidades.append(i + 1)

        elif categoria == "Linaje de ultratumba":
            if (i + 1) % 3 == 0:
                oportunidades.append(i + 1)

        elif categoria == "Linaje marino":
            if mes_calendario == 6:
                oportunidades.append(i + 1)

    return oportunidades


def probabilidad_base(categoria, edad):
    if categoria == "Linaje humanoide":
        return fertilidad_humana(edad)

    if categoria == "Linaje feral":
        return 0.40

    if categoria == "Linaje de ultratumba":
        return 0.06

    if categoria == "Linaje marino":
        return 0.30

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
# 7. CONCEPCIÓN NORMAL
# =====================================================

def calcular_concepcion(
    categoria_gestante,
    categoria_otro,
    edad_gestante,
    meses_intento,
    mes_inicio,
    efecto,
    rng
):
    oportunidades = obtener_oportunidades(
        categoria_gestante,
        meses_intento,
        mes_inicio
    )

    modificador_a = MODIFICADORES_CATEGORIA[categoria_gestante]
    modificador_b = MODIFICADORES_CATEGORIA[categoria_otro]

    modificador_pareja = math.sqrt(
        modificador_a * modificador_b
    )

    multiplicador_efecto = calcular_efecto(efecto, rng)

    probabilidad = probabilidad_base(
        categoria_gestante,
        edad_gestante
    )

    probabilidad *= modificador_pareja
    probabilidad *= multiplicador_efecto
    probabilidad = min(probabilidad, 0.95)

    for mes in oportunidades:
        if rng.random() < probabilidad:
            mes_calendario = (
                (mes_inicio - 1 + mes - 1) % 12
            ) + 1

            return {
                "concebido": True,
                "mes": mes,
                "mes_calendario": mes_calendario,
                "probabilidad": probabilidad,
                "multiplicador": multiplicador_efecto,
                "oportunidades": len(oportunidades)
            }

    return {
        "concebido": False,
        "mes": None,
        "mes_calendario": None,
        "probabilidad": probabilidad,
        "multiplicador": multiplicador_efecto,
        "oportunidades": len(oportunidades)
    }


# =====================================================
# 8. NÚMERO DE BEBÉS
# =====================================================

def calcular_numero_bebes(categoria, raza_a, raza_b, rng):

    if raza_a == "Lobo" and raza_b == "Lobo":
        cantidad = rng.choices(
            [1, 2, 3],
            weights=[20, 45, 35],
            k=1
        )[0]

        identicos = cantidad == 2 and rng.random() < 0.20
        return cantidad, identicos

    if categoria == "Linaje feral":
        cantidad = rng.choices(
            [1, 2, 3],
            weights=[55, 30, 15],
            k=1
        )[0]

        identicos = cantidad == 2 and rng.random() < 0.20
        return cantidad, identicos

    if categoria == "Linaje marino":
        cantidad = rng.choices(
            [1, 2, 3],
            weights=[99.5, 0.45, 0.05],
            k=1
        )[0]

        identicos = cantidad == 2 and rng.random() < 0.20
        return cantidad, identicos

    cantidad = rng.choices(
        [1, 2, 3],
        weights=[98.4, 1.5, 0.1],
        k=1
    )[0]

    identicos = cantidad == 2 and rng.random() < 0.20
    return cantidad, identicos


# =====================================================
# 9. COMPOSICIÓN RACIAL
# =====================================================

def calcular_composicion(
    raza_a,
    raza_b,
    efecto,
    raza_favorecida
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

def heredar_habilidades(raza_principal, composicion, rng):
    habilidades_principales = obtener_habilidades(
        raza_principal
    )

    heredadas = list(habilidades_principales)

    otras_razas = [
        raza for raza in composicion
        if raza != raza_principal
    ]

    for raza_secundaria in otras_razas:
        porcentaje = composicion[raza_secundaria]

        habilidades_secundarias = obtener_habilidades(
            raza_secundaria
        )

        if porcentaje >= 40:
            cantidad = min(
                len(habilidades_secundarias),
                rng.randint(1, 2)
            )

            heredadas.extend(
                rng.sample(habilidades_secundarias, cantidad)
            )

        elif rng.random() < 0.25:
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
        raza_favorecida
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
    if cantidad == 2 and identicos:
        primero = generar_bebe(
            raza_a,
            raza_b,
            efecto,
            raza_favorecida,
            rng
        )

        segundo = {
            "sexo": primero["sexo"],
            "raza": primero["raza"],
            "composicion": dict(primero["composicion"]),
            "habilidades": list(primero["habilidades"])
        }

        return [primero, segundo]

    return [
        generar_bebe(
            raza_a,
            raza_b,
            efecto,
            raza_favorecida,
            rng
        )
        for _ in range(cantidad)
    ]


# =====================================================
# 12. GENERAR BEBÉS EN MODO ADMIN
# =====================================================

def generar_bebes_admin(cantidad, raza_a, raza_b, rng):

    return [
        generar_bebe(
            raza_a,
            raza_b,
            "Ninguno",
            None,
            rng
        )
        for _ in range(cantidad)
    ]


# =====================================================
# 13. TARJETA DE NACIMIENTO PNG
# =====================================================

def mostrar_tarjeta_compartible(registro):

    nombre_a = html.escape(registro["progenitor_a"]["nombre"])
    nombre_b = html.escape(registro["progenitor_b"]["nombre"])

    if not registro["concebido"]:

        contenido = """
        <h1>¡Anuncio de nacimiento!</h1>
        <h2 class="felicidades">¡Todavía no hay novedades!</h2>
        <p class="subtitulo">
            No hubo concepción durante el período seleccionado.
        </p>
        """

        altura = 500

    else:

        cantidad = len(registro["bebes"])
        tarjetas_bebes = ""

        for i, bebe in enumerate(registro["bebes"], start=1):

            composicion_html = ""

            for raza, porcentaje in bebe["composicion"].items():
                composicion_html += (
                    f"<div>{html.escape(str(raza))}: "
                    f"{porcentaje:.0f}%</div>"
                )

            habilidades_html = "".join(
                f"<li>{html.escape(str(habilidad))}</li>"
                for habilidad in bebe["habilidades"]
            )

            tarjetas_bebes += f"""
            <div class="bebe">
                <h3>Bebé #{i}</h3>
                <h2>{html.escape(str(bebe["sexo"]))}</h2>
                <h3 class="raza">{html.escape(str(bebe["raza"]))}</h3>

                <div class="detalle">
                    <strong>Composición de linaje</strong>
                    {composicion_html}

                    <strong>Habilidades heredadas</strong>
                    <ul>{habilidades_html}</ul>
                </div>
            </div>
            """

        if registro.get("identicos"):
            tipo_nacimiento = "Gemelos idénticos"
        elif cantidad == 2:
            tipo_nacimiento = "Mellizos"
        else:
            tipo_nacimiento = ""

        extra = (
            f'<p class="tipo">{tipo_nacimiento}</p>'
            if tipo_nacimiento else ""
        )

        mes = MESES[registro["mes_calendario"] - 1]

        contenido = f"""
        <h1>¡Anuncio de nacimiento!</h1>
        <h2 class="felicidades">¡Felicidades!</h2>

        <h1 class="padres">{nombre_a} y {nombre_b}</h1>

        <h2 class="anuncio">
            ¡Han tenido {cantidad} bebé{"s" if cantidad != 1 else ""}!
        </h2>

        <p class="subtitulo">
            ¡Un nuevo integrante ha llegado!
        </p>

        {extra}

        <div class="bebes">
            {tarjetas_bebes}
        </div>

        <h3 class="mes">Mes de concepción: {mes}</h3>
        """

        altura = max(900, 650 + cantidad * 390)

    tarjeta = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                padding: 3px;
                font-family: Arial, Helvetica, sans-serif;
                color: #70475b;
                background: #ffffff;
            }}

            #tarjeta {{
                width: 100%;
                min-height: 430px;
                padding: 42px 35px 32px;
                background: #f8eaf0;
                border: 2px solid #e3c4d0;
                border-radius: 28px;
                text-align: center;
                overflow: hidden;
            }}

            h1 {{
                color: #98546f;
                font-size: 32px;
                margin: 18px 0 26px;
            }}

            .felicidades {{
                color: #98546f;
                font-size: 29px;
                margin: 22px 0 26px;
            }}

            .padres {{
                color: #704052;
                font-size: 35px;
                margin: 24px 0;
            }}

            .anuncio {{
                color: #98546f;
                font-size: 32px;
                margin: 22px 0;
            }}

            .subtitulo {{
                font-size: 20px;
                margin: 24px 0 26px;
            }}

            .tipo {{
                font-size: 18px;
                font-weight: bold;
                color: #98546f;
            }}

            .bebes {{
                display: flex;
                flex-wrap: wrap;
                justify-content: flex-start;
                align-items: stretch;
                gap: 22px;
                margin: 22px 0;
                text-align: left;
            }}

            .bebe {{
                width: 400px;
                max-width: 100%;
                min-height: 350px;
                background: #ffffff;
                border-radius: 19px;
                padding: 25px 18px;
                color: #70475b;
                overflow-wrap: anywhere;
            }}

            .bebe h3 {{
                text-align: center;
                font-size: 23px;
                color: #98546f;
                margin: 15px 0 25px;
            }}

            .bebe h2 {{
                text-align: center;
                font-size: 29px;
                color: #704052;
                margin: 22px 0;
            }}

            .bebe .raza {{
                font-size: 20px;
                color: #704052;
                margin: 20px 0 25px;
            }}

            .detalle {{
                font-size: 20px;
                line-height: 1.35;
            }}

            .detalle strong {{
                display: block;
                margin-top: 5px;
                font-size: 20px;
            }}

            .detalle ul {{
                padding-left: 25px;
                margin-top: 16px;
                margin-bottom: 12px;
            }}

            .mes {{
                font-size: 20px;
                margin-top: 32px;
                color: #70475b;
            }}

            .pie {{
                color: #98677d;
                font-size: 14px;
                margin-top: 32px;
                line-height: 1.2;
            }}

            .acciones {{
                display: flex;
                justify-content: center;
                margin: 18px auto;
            }}

            button {{
                background: #98546f;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 13px 24px;
                font-size: 16px;
                cursor: pointer;
            }}

            button:disabled {{
                opacity: 0.6;
                cursor: wait;
            }}
        </style>
    </head>

    <body>

        <div id="tarjeta">
            {contenido}

            <div class="pie">
                OC some simulator<br>
                Registro de descendencia
            </div>
        </div>

        <div class="acciones">
            <button id="compartir" onclick="compartir()">
                Copiar imagen PNG
            </button>
        </div>

        <script>
            async function compartir() {{

                const tarjeta = document.getElementById("tarjeta");
                const boton = document.getElementById("compartir");

                boton.disabled = true;
                boton.innerText = "Generando imagen...";

                try {{

                    if (typeof html2canvas === "undefined") {{
                        throw new Error("No se pudo cargar html2canvas.");
                    }}

                    const canvas = await html2canvas(tarjeta, {{
                        scale: 2,
                        backgroundColor: "#f8eaf0",
                        useCORS: true,
                        logging: false
                    }});

                    const blob = await new Promise(resolve => {{
                        canvas.toBlob(resolve, "image/png");
                    }});

                    if (!blob) {{
                        throw new Error("No se pudo generar el PNG.");
                    }}

                    // Copiar imagen al portapapeles.
                    try {{

                        if (
                            navigator.clipboard &&
                            window.ClipboardItem
                        ) {{

                            const item = new ClipboardItem({{
                                "image/png": blob
                            }});

                            await navigator.clipboard.write([item]);

                            alert(
                                "¡Imagen PNG copiada! Ya puedes pegarla."
                            );

                            return;
                        }}

                    }} catch (error) {{
                        console.log(
                            "No se pudo copiar directamente:",
                            error
                        );
                    }}

                    // Compartir como archivo.
                    try {{

                        const archivo = new File(
                            [blob],
                            "anuncio-de-nacimiento.png",
                            {{ type: "image/png" }}
                        );

                        if (
                            navigator.share &&
                            navigator.canShare &&
                            navigator.canShare({{ files: [archivo] }})
                        ) {{

                            await navigator.share({{
                                title: "¡Anuncio de nacimiento!",
                                files: [archivo]
                            }});

                            return;
                        }}

                    }} catch (error) {{

                        if (error.name === "AbortError") {{
                            return;
                        }}
                    }}

                    // Descargar PNG como alternativa.
                    const url = URL.createObjectURL(blob);
                    const enlace = document.createElement("a");

                    enlace.href = url;
                    enlace.download = "anuncio-de-nacimiento.png";

                    document.body.appendChild(enlace);
                    enlace.click();
                    enlace.remove();

                    setTimeout(
                        () => URL.revokeObjectURL(url),
                        2000
                    );

                    alert(
                        "Tu imagen PNG se descargó. Ya puedes compartirla."
                    );

                }} catch (error) {{

                    console.error(error);

                    alert(
                        "No se pudo generar la imagen. Intenta nuevamente."
                    );

                }} finally {{

                    boton.disabled = false;
                    boton.innerText = "Copiar imagen PNG";
                }}
            }}
        </script>

    </body>
    </html>
    """

    components.html(
        tarjeta,
        height=altura,
        scrolling=True
    )


# =====================================================
# 14. MOSTRAR RESULTADOS
# =====================================================

def mostrar_resultado(registro):

    if not registro["concebido"]:

        if registro.get("modo_manual"):
            st.warning(
                "Concepción establecida manualmente: "
                "no hubo embarazo."
            )
        else:
            st.error("No ocurrió la concepción.")

        if not registro.get("modo_manual"):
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


# =====================================================
# 15. INTERFAZ DE PROGENITORES
# =====================================================

st.header("1. Configuración de progenitores")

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


progenitor_a = crear_progenitor(col_a, "A")
progenitor_b = crear_progenitor(col_b, "B")

st.divider()


# =====================================================
# 16. CONFIGURACIÓN REPRODUCTIVA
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


# =====================================================
# 17. EFECTOS ESPECIALES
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


# =====================================================
# 18. EJECUTAR SIMULACIÓN NORMAL
# =====================================================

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
        "bebes": [],
        "modo_manual": False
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

    registro["numero"] = len(st.session_state.historial) + 1

    st.session_state.historial.append(registro)

    st.session_state["registro_seleccionado"] = (
        registro["numero"] - 1
    )


# =====================================================
# 19. MODO ADMIN
# =====================================================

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


# =====================================================
# 20. HISTORIAL DE SIMULACIONES
# =====================================================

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

        modo = "Admin" if r.get("modo_manual") else "Normal"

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

    st.write(
        f"**Tipo de simulación:** "
        f"{'Manual (Admin)' if registro.get('modo_manual') else 'Normal'}"
    )

    st.write(
        f"**Efecto:** {registro['efecto']}"
    )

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


# =====================================================
# 21. NOTAS
# =====================================================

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
