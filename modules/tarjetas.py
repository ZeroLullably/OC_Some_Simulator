
import html

import streamlit as st
import streamlit.components.v1 as components

from modules.configuracion import MESES
from modules.apariencia import obtener_colores_tema


def mostrar_tarjeta_compartible(registro):
    colores = obtener_colores_tema()

    fondo = colores["fondo"]
    superficie = colores["tarjeta"]
    principal = colores["principal"]
    secundario = colores["secundario"]
    terciario = colores["terciario"]
    texto = colores["texto"]
    texto_secundario = colores["texto_secundario"]
    borde = colores["borde"]

    nombre_a = html.escape(
        str(registro["progenitor_a"]["nombre"])
    )
    nombre_b = html.escape(
        str(registro["progenitor_b"]["nombre"])
    )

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
        es_huevos = registro.get("tipo_cria") == "huevos"

        etiqueta = "huevos" if es_huevos else "bebés"
        etiqueta_individual = "Huevo" if es_huevos else "Bebé"

        tarjetas_bebes = ""

        for i, bebe in enumerate(registro["bebes"], start=1):
            composicion_razas_html = ""

            for raza, porcentaje in bebe.get(
                "composicion", {}
            ).items():
                composicion_razas_html += (
                    f"<div>{html.escape(str(raza))}: "
                    f"{porcentaje:.1f}%</div>"
                )

            composicion_linajes_html = ""

            for linaje, porcentaje in bebe.get(
                "composicion_linajes", {}
            ).items():
                composicion_linajes_html += (
                    f"<div>{html.escape(str(linaje))}: "
                    f"{porcentaje:.1f}%</div>"
                )

            habilidades_html = "".join(
                f"<li>{html.escape(str(habilidad))}</li>"
                for habilidad in bebe.get("habilidades", [])
            )

            tarjetas_bebes += f"""
            <div class="bebe">
                <h3>{etiqueta_individual} #{i}</h3>

                <h2>{html.escape(str(bebe["sexo"]))}</h2>

                <h3 class="raza">
                    {html.escape(str(bebe["raza"]))}
                </h3>

                <div class="detalle">
                    <strong>Composición genética de linajes</strong>
                    {composicion_linajes_html}

                    <strong>Composición genética de razas</strong>
                    {composicion_razas_html}

                    <strong>Habilidades heredadas</strong>
                    <ul>{habilidades_html}</ul>
                </div>
            </div>
            """

        if registro.get("identicos") and not es_huevos:
            tipo_nacimiento = "Gemelos idénticos"
        elif cantidad == 2 and not es_huevos:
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

        <h1 class="padres">
            {nombre_a} y {nombre_b}
        </h1>

        <h2 class="anuncio">
            ¡Han tenido {cantidad} {etiqueta}!
        </h2>

        <p class="subtitulo">
            ¡Un nuevo integrante ha llegado!
        </p>

        {extra}

        <div class="bebes">
            {tarjetas_bebes}
        </div>

        <h3 class="mes">
            Mes de concepción: {mes}
        </h3>
        """

        altura = max(900, 650 + cantidad * 390)

    tarjeta = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                padding: 3px;
                font-family: Arial, Helvetica, sans-serif;
                color: {texto};
                background: {fondo};
            }}

            #tarjeta {{
                width: 100%;
                min-height: 430px;
                padding: 42px 35px 32px;
                background: {superficie};
                border: 2px solid {borde};
                border-radius: 28px;
                text-align: center;
                overflow: hidden;
            }}

            h1 {{
                color: {principal};
                font-size: 32px;
                margin: 18px 0 26px;
            }}

            .felicidades {{
                color: {secundario};
                font-size: 29px;
                margin: 22px 0 26px;
            }}

            .padres {{
                color: {texto};
                font-size: 35px;
                margin: 24px 0;
                overflow-wrap: anywhere;
            }}

            .anuncio {{
                color: {principal};
                font-size: 32px;
                margin: 22px 0;
            }}

            .subtitulo {{
                color: {texto_secundario};
                font-size: 20px;
                margin: 24px 0 26px;
            }}

            .tipo {{
                font-size: 18px;
                font-weight: bold;
                color: {secundario};
            }}

            .bebes {{
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                align-items: stretch;
                gap: 22px;
                margin: 22px 0;
                text-align: left;
            }}

            .bebe {{
                width: 400px;
                max-width: 100%;
                min-height: 350px;
                background: {fondo};
                border: 1px solid {borde};
                border-top: 5px solid {terciario};
                border-radius: 19px;
                padding: 25px 18px;
                color: {texto};
                overflow-wrap: anywhere;
            }}

            .bebe h3 {{
                text-align: center;
                font-size: 23px;
                color: {secundario};
                margin: 15px 0 25px;
            }}

            .bebe h2 {{
                text-align: center;
                font-size: 29px;
                color: {texto};
                margin: 22px 0;
            }}

            .bebe .raza {{
                font-size: 20px;
                color: {principal};
                margin: 20px 0 25px;
            }}

            .detalle {{
                font-size: 18px;
                line-height: 1.4;
                color: {texto};
            }}

            .detalle strong {{
                display: block;
                margin-top: 14px;
                font-size: 18px;
                color: {secundario};
            }}

            .detalle ul {{
                padding-left: 25px;
                margin-top: 12px;
                margin-bottom: 12px;
            }}

            .mes {{
                font-size: 20px;
                margin-top: 32px;
                color: {texto_secundario};
            }}

            .pie {{
                color: {texto_secundario};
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
                background: {principal};
                color: {texto};
                border: 1px solid {borde};
                border-radius: 10px;
                padding: 13px 24px;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
            }}

            button:hover {{
                background: {secundario};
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
                        backgroundColor: "{superficie}",
                        useCORS: true,
                        logging: false
                    }});

                    const blob = await new Promise(resolve => {{
                        canvas.toBlob(resolve, "image/png");
                    }});

                    if (!blob) {{
                        throw new Error("No se pudo generar el PNG.");
                    }}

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
