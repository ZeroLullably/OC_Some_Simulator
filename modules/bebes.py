from modules.configuracion import obtener_habilidades


# --------------------------------------------------
# DISTRIBUCIONES DE CANTIDAD
# --------------------------------------------------

DISTRIBUCIONES = {
    "Linaje humanoide": {
        1: 99.59,
        2: 0.40,
        3: 0.01
    },
    "Linaje de ultratumba": {
        1: 99.59,
        2: 0.40,
        3: 0.01
    },
    "Linaje marino": {
        1: 99.0,
        2: 0.95,
        3: 0.05
    },
    "Linaje dracónico": {
        1: 70.0,
        2: 25.0,
        3: 5.0
    }
}


DISTRIBUCIONES_FERAL = {
    "Canino": {
        "Lobo": {
            1: 5, 2: 10, 3: 20, 4: 30, 5: 35
        },
        "Kitsune": {
            1: 5, 2: 10, 3: 20, 4: 35, 5: 30
        },
        "Perro": {
            1: 5, 2: 10, 3: 20, 4: 30, 5: 35
        },
        "default": {
            1: 5, 2: 10, 3: 20, 4: 30, 5: 35
        }
    },

    "Felino": {
        "default": {
            1: 5, 2: 10, 3: 25, 4: 35, 5: 25
        }
    },

    "Lagomorfo": {
        "default": {
            1: 1, 2: 2, 3: 7, 4: 15, 5: 20,
            6: 18, 7: 15, 8: 10, 9: 7, 10: 5
        }
    },

    "Otros mamíferos": {
        "default": {
            1: 25, 2: 30, 3: 25, 4: 12, 5: 8
        }
    },

    "Aves": {
        "default": {
            1: 10, 2: 30, 3: 30,
            4: 20, 5: 7, 6: 3
        }
    },

    "Reptiles": {
        "Pequeño": {
            1: 40, 2: 35, 3: 10,
            4: 8, 5: 5, 6: 2
        },

        "Serpentino": {
            1: 3, 2: 3, 3: 3, 4: 3, 5: 3,
            6: 11, 7: 11, 8: 11, 9: 11, 10: 11,
            11: 6, 12: 6, 13: 6, 14: 6, 15: 6
        },

        "Grande": {
            1: 2, 2: 2, 3: 2, 4: 2, 5: 2,
            6: 5, 7: 5, 8: 5, 9: 5, 10: 5,
            11: 3.5, 12: 3.5, 13: 3.5, 14: 3.5,
            15: 3.5, 16: 3.5, 17: 3.5, 18: 3.5,
            19: 3.5, 20: 3.5,
            21: 3, 22: 3, 23: 3, 24: 3, 25: 3,
            26: 3, 27: 3, 28: 3, 29: 3, 30: 3
        }
    }
}


# --------------------------------------------------
# COMPOSICIONES GENÉTICAS
# --------------------------------------------------

def obtener_composicion_linajes(progenitor):
    if progenitor["categoria"] == "Linaje mixto":
        return dict(progenitor.get("composicion_linajes", {}))

    return {
        progenitor["categoria"]: 100.0
    }


def combinar_composiciones_linajes(progenitor_a, progenitor_b):
    """
    Cada progenitor aporta el 50% de la composición genética.
    """

    composicion_a = obtener_composicion_linajes(progenitor_a)
    composicion_b = obtener_composicion_linajes(progenitor_b)

    resultado = {}

    for linaje, porcentaje in composicion_a.items():
        resultado[linaje] = (
            resultado.get(linaje, 0.0) + porcentaje * 0.5
        )

    for linaje, porcentaje in composicion_b.items():
        resultado[linaje] = (
            resultado.get(linaje, 0.0) + porcentaje * 0.5
        )

    return resultado


def obtener_composicion_razas(progenitor):
    """
    Convierte las razas de un progenitor en una composición ponderada.
    """

    if progenitor["categoria"] == "Linaje mixto":
        composicion_linajes = progenitor.get(
            "composicion_linajes", {}
        )
        razas_por_linaje = progenitor.get(
            "razas_por_linaje", {}
        )

        resultado = {}

        for linaje, porcentaje in composicion_linajes.items():
            raza = razas_por_linaje.get(linaje)

            if raza:
                resultado[raza] = (
                    resultado.get(raza, 0.0) + porcentaje
                )

        return resultado

    return {
        progenitor["raza"]: 100.0
    }


def combinar_composiciones_razas(
    progenitor_a,
    progenitor_b,
    efecto,
    raza_favorecida
):
    composicion_a = obtener_composicion_razas(progenitor_a)
    composicion_b = obtener_composicion_razas(progenitor_b)

    resultado = {}

    for raza, porcentaje in composicion_a.items():
        resultado[raza] = (
            resultado.get(raza, 0.0) + porcentaje * 0.5
        )

    for raza, porcentaje in composicion_b.items():
        resultado[raza] = (
            resultado.get(raza, 0.0) + porcentaje * 0.5
        )

    if efecto == "Efecto de linaje" and raza_favorecida:
        otras_razas = {
            raza: porcentaje
            for raza, porcentaje in resultado.items()
            if raza != raza_favorecida
        }

        if raza_favorecida in resultado and otras_razas:
            total_otras = sum(otras_razas.values())

            resultado = {
                raza_favorecida: 90.0
            }

            for raza, porcentaje in otras_razas.items():
                resultado[raza] = (
                    10.0 * porcentaje / total_otras
                )

    total = sum(resultado.values())

    if total <= 0:
        return {"Rasgos personalizados": 100.0}

    return {
        raza: porcentaje * 100.0 / total
        for raza, porcentaje in resultado.items()
    }


# --------------------------------------------------
# IDENTIFICAR SI SE GENERAN HUEVOS
# --------------------------------------------------

def es_oviparo(progenitor):
    if progenitor["categoria"] == "Linaje feral":
        return progenitor.get("categoria_feral") in [
            "Aves", "Reptiles"
        ]

    if progenitor["categoria"] == "Linaje mixto":
        composicion = progenitor.get("composicion_linajes", {})

        return (
            composicion.get("Linaje feral", 0) > 0
            and progenitor.get("categoria_feral") in [
                "Aves", "Reptiles"
            ]
        )

    return False


# --------------------------------------------------
# DISTRIBUCIÓN DE CADA PROGENITOR
# --------------------------------------------------

def distribucion_progenitor(progenitor):
    categoria = progenitor["categoria"]

    if categoria == "Linaje mixto":
        composicion = progenitor.get("composicion_linajes", {})
        resultado = {}

        for linaje, porcentaje in composicion.items():
            copia = dict(progenitor)
            copia["categoria"] = linaje

            distribucion = distribucion_progenitor(copia)

            for cantidad, probabilidad in distribucion.items():
                resultado[cantidad] = (
                    resultado.get(cantidad, 0.0)
                    + probabilidad * porcentaje / 100.0
                )

        return resultado

    if categoria != "Linaje feral":
        return dict(
            DISTRIBUCIONES.get(
                categoria,
                DISTRIBUCIONES["Linaje humanoide"]
            )
        )

    categoria_feral = progenitor.get(
        "categoria_feral",
        "Otros mamíferos"
    )

    if categoria_feral == "Reptiles":
        subcategoria = progenitor.get(
            "subcategoria_reptil",
            "Pequeño"
        )

        return dict(
            DISTRIBUCIONES_FERAL["Reptiles"].get(
                subcategoria,
                DISTRIBUCIONES_FERAL["Reptiles"]["Pequeño"]
            )
        )

    raza = progenitor.get("raza")

    perfiles = DISTRIBUCIONES_FERAL.get(
        categoria_feral,
        DISTRIBUCIONES_FERAL["Otros mamíferos"]
    )

    return dict(
        perfiles.get(
            raza,
            perfiles.get("default", next(iter(perfiles.values())))
        )
    )


# --------------------------------------------------
# DISTRIBUCIÓN DE LA PAREJA
# --------------------------------------------------

def obtener_distribucion_bebes(
    progenitor_a,
    progenitor_b,
    progenitor_gestante
):
    """
    Para aves y reptiles se utiliza la distribución del progenitor
    gestante, porque determina la cantidad de huevos puestos.

    Para los demás casos se promedian las distribuciones parentales.
    """

    if es_oviparo(progenitor_gestante):
        return distribucion_progenitor(progenitor_gestante)

    perfil_a = distribucion_progenitor(progenitor_a)
    perfil_b = distribucion_progenitor(progenitor_b)

    cantidades = set(perfil_a) | set(perfil_b)

    resultado = {
        cantidad: (
            perfil_a.get(cantidad, 0.0)
            + perfil_b.get(cantidad, 0.0)
        ) / 2.0
        for cantidad in cantidades
    }

    total = sum(resultado.values())

    if total <= 0:
        return {1: 100.0}

    return {
        cantidad: porcentaje * 100.0 / total
        for cantidad, porcentaje in resultado.items()
    }


# --------------------------------------------------
# CALCULAR NÚMERO DE BEBÉS O HUEVOS
# --------------------------------------------------

def calcular_numero_bebes(
    progenitor_a,
    progenitor_b,
    progenitor_gestante,
    rng,
    probabilidades=None
):
    if probabilidades is None:
        distribucion = obtener_distribucion_bebes(
            progenitor_a,
            progenitor_b,
            progenitor_gestante
        )
    else:
        distribucion = probabilidades

    distribucion_valida = {
        int(cantidad): float(probabilidad)
        for cantidad, probabilidad in distribucion.items()
        if float(probabilidad) > 0
    }

    total = sum(distribucion_valida.values())

    if total <= 0:
        raise ValueError(
            "La distribución debe contener probabilidades mayores que cero."
        )

    cantidades = list(distribucion_valida.keys())
    pesos = list(distribucion_valida.values())

    cantidad = rng.choices(
        cantidades,
        weights=pesos,
        k=1
    )[0]

    # Los huevos no se consideran gemelos idénticos.
    if es_oviparo(progenitor_gestante):
        return cantidad, False

    # Aproximación general: un tercio de los pares de gemelos
    # son idénticos y dos tercios son mellizos.
    identicos = (
        cantidad == 2
        and rng.random() < (1 / 3)
    )

    return cantidad, identicos


# --------------------------------------------------
# HERENCIA DE HABILIDADES
# --------------------------------------------------

def elegir_raza_principal(composicion, rng):
    razas = list(composicion.keys())
    pesos = list(composicion.values())

    return rng.choices(
        razas,
        weights=pesos,
        k=1
    )[0]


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

        elif rng.random() < porcentaje / 100.0:
            heredadas.append(
                rng.choice(habilidades_secundarias)
            )

    return list(dict.fromkeys(heredadas))


# --------------------------------------------------
# GENERAR UNA CRÍA O UN HUEVO
# --------------------------------------------------

def generar_bebe(
    progenitor_a,
    progenitor_b,
    efecto,
    raza_favorecida,
    rng,
    composicion_linajes=None
):
    sexo = rng.choices(
        ["Niño", "Niña"],
        weights=[51.2, 48.8],
        k=1
    )[0]

    composicion_razas = combinar_composiciones_razas(
        progenitor_a,
        progenitor_b,
        efecto,
        raza_favorecida
    )

    raza_principal = elegir_raza_principal(
        composicion_razas,
        rng
    )

    habilidades = heredar_habilidades(
        raza_principal,
        composicion_razas,
        rng
    )

    return {
        "sexo": sexo,
        "raza": raza_principal,
        "composicion": composicion_razas,
        "composicion_linajes": (
            composicion_linajes
            if composicion_linajes is not None
            else combinar_composiciones_linajes(
                progenitor_a,
                progenitor_b
            )
        ),
        "habilidades": habilidades
    }


# --------------------------------------------------
# GENERAR DESCENDENCIA
# --------------------------------------------------

def generar_hermanos(
    cantidad,
    identicos,
    progenitor_a,
    progenitor_b,
    efecto,
    raza_favorecida,
    rng,
    oviparo=False
):
    composicion_linajes = combinar_composiciones_linajes(
        progenitor_a,
        progenitor_b
    )

    if cantidad == 2 and identicos and not oviparo:
        primero = generar_bebe(
            progenitor_a,
            progenitor_b,
            efecto,
            raza_favorecida,
            rng,
            composicion_linajes
        )

        segundo = {
            "sexo": primero["sexo"],
            "raza": primero["raza"],
            "composicion": dict(primero["composicion"]),
            "composicion_linajes": dict(
                primero["composicion_linajes"]
            ),
            "habilidades": list(primero["habilidades"])
        }

        return [primero, segundo]

    # Cada huevo se genera individualmente, por lo que
    # cada uno recibe su propio sexo y composición.
    return [
        generar_bebe(
            progenitor_a,
            progenitor_b,
            efecto,
            raza_favorecida,
            rng,
            composicion_linajes
        )
        for _ in range(cantidad)
    ]


# --------------------------------------------------
# COMPATIBILIDAD CON GENERACIÓN ADMINISTRATIVA
# --------------------------------------------------

def generar_bebes_admin(
    cantidad,
    progenitor_a,
    progenitor_b,
    rng
):
    return generar_hermanos(
        cantidad,
        False,
        progenitor_a,
        progenitor_b,
        "Ninguno",
        None,
        rng,
        es_oviparo(progenitor_a)
    )
