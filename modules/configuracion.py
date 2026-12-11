MESES = [
    "Enero", "Febrero", "Marzo", "Abril",
    "Mayo", "Junio", "Julio", "Agosto",
    "Septiembre", "Octubre", "Noviembre", "Diciembre"
]

CATEGORIAS = [
    "Linaje humanoide",
    "Linaje feral",
    "Linaje marino",
    "Linaje de ultratumba",
    "Linaje dracónico",
    "Linaje mixto"
]

# --------------------------------------------------
# LINAJE FERAL
# --------------------------------------------------

DESCRIPCIONES_FERAL = {
    "Canino": (
        "Criaturas con características semejantes a lobos, "
        "zorros, perros y otros cánidos."
    ),
    "Felino": (
        "Criaturas con características semejantes a gatos "
        "y otros felinos."
    ),
    "Lagomorfo": (
        "Criaturas semejantes a conejos y liebres, "
        "generalmente con camadas numerosas."
    ),
    "Aves": (
        "Criaturas ovíparas con características reproductivas "
        "semejantes a las aves."
    ),
    "Reptiles": (
        "Criaturas ovíparas con características reproductivas "
        "semejantes a los reptiles."
    ),
    "Otros mamíferos": (
        "Mamíferos que no pertenecen a las categorías anteriores."
    )
}

# El orden visual se define aquí.
# "Canino" se conserva como clave interna para no afectar
# las distribuciones ni las razas existentes.
CATEGORIAS_FERAL = [
    "Canino",
    "Felino",
    "Lagomorfo",
    "Aves",
    "Reptiles",
    "Otros mamíferos"
]

RAZAS_FERAL = {
    "Canino": [
        "Lobo", "Kitsune", "Perro", "Chacal",
        "Coyote", "Otro cánido"
    ],
    "Felino": [
        "Gato", "León", "Tigre", "Lince", "Otro felino"
    ],
    "Lagomorfo": [
        "Conejo", "Liebre", "Otro lagomorfo"
    ],
    "Otros mamíferos": [
        "Ciervo", "Oso", "Murciélago",
        "Roedor", "Otro mamífero"
    ],
    "Aves": [
        "Cuervo", "Búho", "Águila", "Cisne", "Otra ave"
    ],
    "Reptiles": []
}

RAZAS_REPTILES_POR_TIPO = {
    "Pequeño": [
        "Gecko", "Camaleón", "Anolis", "Lagartija",
        "Esquinco", "Otro reptil pequeño"
    ],
    "Serpentino": [
        "Serpiente", "Boa", "Pitón", "Víbora",
        "Cobra", "Otro reptil serpentino"
    ],
    "Grande": [
        "Iguana", "Dragón de Komodo", "Tortuga gigante",
        "Cocodrilo", "Caimán", "Otro reptil grande"
    ]
}

SUBCATEGORIAS_REPTILES = [
    "Pequeño",
    "Serpentino",
    "Grande"
]

# --------------------------------------------------
# RAZAS DE LOS DEMÁS LINAJES
# --------------------------------------------------

RAZAS_POR_CATEGORIA = {
    "Linaje humanoide": [
        "Humano", "Ángel", "Demonio", "Elfo",
        "Brujo", "Hada", "Otra"
    ],
    "Linaje marino": [
        "Sirena", "Tritón", "Kelpie", "Otra"
    ],
    "Linaje de ultratumba": [
        "Vampiro", "Fantasma", "No muerto", "Otra"
    ],
    "Linaje dracónico": [
        "Dragón alado",
        "Dragón serpentino",
        "Dragón marino",
        "Dragón terrestre",
        "Otro dragón"
    ]
}

# --------------------------------------------------
# LINAJES QUE PUEDEN FORMAR PARTE DE UNO MIXTO
# --------------------------------------------------

LINAJES_MEZCLABLES = [
    "Linaje humanoide",
    "Linaje feral",
    "Linaje marino",
    "Linaje de ultratumba",
    "Linaje dracónico"
]

# --------------------------------------------------
# MODIFICADORES GENERALES
# --------------------------------------------------

MODIFICADORES_CATEGORIA = {
    "Linaje humanoide": 1.00,
    "Linaje feral": 1.00,
    "Linaje marino": 1.00,
    "Linaje de ultratumba": 0.50,
    "Linaje dracónico": 1.00
}

# --------------------------------------------------
# HABILIDADES
# --------------------------------------------------

HABILIDADES = {
    "Humano": [
        "Fisiología humana",
        "Adaptabilidad"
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
    "Brujo": [
        "Magia natural",
        "Sensibilidad a las energías mágicas"
    ],
    "Hada": [
        "Alas",
        "Generación de polvo mágico",
        "Cambio de tamaño",
        "Comunicación con plantas y animales"
    ],
    "Vampiro": [
        "No aparece en espejos",
        "Visión nocturna",
        "Sensibilidad al sol",
        "Transformación en murciélago"
    ],
    "Fantasma": [
        "Posesión de objetos",
        "Naturaleza espectral",
        "Intangibilidad potencial"
    ],
    "No muerto": [
        "Fisiología no muerta",
        "Resistencia sobrenatural"
    ],
    "Lobo": [
        "Transformación voluntaria",
        "Olfato sensible",
        "Oído sensible",
        "Instintos lupinos",
        "Posible descontrol durante la luna llena"
    ],
    "Kitsune": [
        "Transformación",
        "Magia espiritual",
        "Sentidos agudizados",
        "Posible manifestación de colas"
    ],
    "Perro": [
        "Olfato desarrollado",
        "Oído sensible",
        "Instintos caninos"
    ],
    "Gato": [
        "Agilidad elevada",
        "Equilibrio excepcional",
        "Visión nocturna"
    ],
    "Conejo": [
        "Oído sensible",
        "Agilidad",
        "Instinto de alerta"
    ],
    "Cuervo": [
        "Vuelo",
        "Gran memoria",
        "Percepción visual desarrollada"
    ],
    "Búho": [
        "Vuelo silencioso",
        "Visión nocturna",
        "Oído desarrollado"
    ],
    "Águila": [
        "Vuelo",
        "Visión de largo alcance",
        "Garras fuertes"
    ],
    "Serpiente": [
        "Flexibilidad",
        "Percepción de vibraciones",
        "Sensibilidad térmica"
    ],
    "Lagarto": [
        "Regeneración parcial",
        "Agilidad",
        "Adaptación térmica"
    ],
    "Gecko": [
        "Adherencia a superficies",
        "Agilidad",
        "Regeneración parcial"
    ],
    "Tortuga": [
        "Resistencia",
        "Longevidad",
        "Protección natural"
    ],
    "Cocodrilo": [
        "Gran fuerza",
        "Resistencia",
        "Adaptación acuática"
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
        "Afinidad con cuerpos de agua"
    ],
    "Dragón alado": [
        "Vuelo",
        "Garras",
        "Escamas resistentes"
    ],
    "Dragón serpentino": [
        "Flexibilidad",
        "Afinidad elemental",
        "Movimiento serpentino"
    ],
    "Dragón marino": [
        "Respiración acuática",
        "Afinidad con el agua",
        "Escamas resistentes"
    ],
    "Dragón terrestre": [
        "Gran fuerza",
        "Resistencia",
        "Afinidad con la tierra"
    ],
    "Otro dragón": [
        "Características dracónicas personalizadas",
        "Escamas resistentes",
        "Afinidad dracónica"
    ]
}


def obtener_habilidades(raza):
    return HABILIDADES.get(
        raza,
        ["Rasgos personalizados por definir"]
    )


def obtener_razas_de_linaje(
    linaje,
    categoria_feral=None,
    subcategoria_reptil=None
):
    """Devuelve las razas disponibles según el linaje y subtipo."""

    if linaje == "Linaje feral":
        if categoria_feral not in RAZAS_FERAL:
            return []

        if categoria_feral == "Reptiles":
            return RAZAS_REPTILES_POR_TIPO.get(
                subcategoria_reptil,
                []
            )

        return RAZAS_FERAL[categoria_feral]

    return RAZAS_POR_CATEGORIA.get(linaje, [])
