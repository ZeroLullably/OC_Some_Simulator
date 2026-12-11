
MESES = [
    "Enero", "Febrero", "Marzo", "Abril",
    "Mayo", "Junio", "Julio", "Agosto",
    "Septiembre", "Octubre", "Noviembre", "Diciembre"
]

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
