import html
import streamlit.components.v1 as components

from modules.configuracion import MESES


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
