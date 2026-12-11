from modules.configuracion import obtener_habilidades


# Distribuciones para mamíferos y otros linajes.
DISTRIBUCIONES = {
    "Linaje humanoide": {
        1: 99.59, 2: 0.40, 3: 0.01
    },
    "Linaje de ultratumba": {
        1: 99.59, 2: 0.40, 3: 0.01
    },
    "Linaje marino": {
        1: 99.0, 2: 0.95, 3: 0.05
    },
    "Linaje dracónico": {
        1: 70.0, 2: 25.0, 3: 5.0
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
        "Otro cánido": {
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
            1: 1, 2: 2, 3: 7, 4: 15,
            5: 20, 6: 18, 7: 15, 8: 10,
            9: 7, 10: 5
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


def es_oviparo(progenitor):
    """
    Determina si el perfil reproductivo corresponde a aves o reptiles.
    """

    if progenitor.get("categoria") == "Linaje feral":
        return progenitor.get("categoria_feral") in [
            "Aves", "Reptiles"
        ]

    if progenitor.get("categoria") == "Linaje mixto":
        composicion = progenitor.get("composicion_linajes", {})

        return (
            composicion.get("Linaje feral", 0) > 0
            and progenitor.get("categoria_feral") in [
                "Aves", "Reptiles"
            ]
        )

    return False


def distribucion_progenitor(progenitor):
    categoria = progenitor["categoria"]

    if categoria == "Linaje mixto":
        composicion = progenitor["composicion_linajes"]
        resultado = {}

        for linaje, porcentaje in composicion.items():
            copia = dict(progenitor)
            copia["categoria"] = linaje

            perfil = distribucion_progenitor(copia)

            for cantidad, probabilidad in perfil.items():
                resultado[cantidad] = (
                    resultado.get(cantidad, 0)
                    + probabilidad * porcentaje / 100
                )

        return resultado

    if categoria != "Linaje feral":
        return DISTRIBUCIONES.get(
            categoria,
            DISTRIBUCIONES["Linaje humanoide"]
        )

    categoria_feral = progenitor.get(
        "categoria_feral",
        "Otros mamíferos"
    )

    subcategoria_reptil = progenitor.get(
        "subcategoria_reptil"
    )

    if categoria_feral == "Reptiles":
        return DISTRIBUCIONES_FERAL["Reptiles"].get(
            subcategoria_reptil,
            DISTRIBUCIONES_FERAL["Reptiles"]["Pequeño"]
        )

    raza = progenitor.get("raza")

    return DISTRIBUCIONES_FERAL[categoria_feral].get(
        raza,
        DISTRIBUCIONES_FERAL[categoria_feral]["default"]
    )


def obtener_distribucion_bebes(
    progenitor_a,
    progenitor_b,
    progenitor_gestante
):
    perfil_a = distribucion_progenitor(progenitor_a)
    perfil_b = distribucion_progenitor(progenitor_b)

    cantidades = set(perfil_a) | set(perfil_b)

    distribucion = {
        cantidad: (
            perfil_a.get(cantidad, 0)
            + perfil_b.get(cantidad, 0)
        ) / 2
        for cantidad in cantidades
    }

    total = sum(distribucion.values())

    if total <= 0:
        return {1: 100.0}

    return {
        cantidad: porcentaje * 100 / total
        for cantidad, porcentaje in distribucion.items()
    }


def calcular_numero_bebes(
    progenitor_a,
    progenitor_b,
    progenitor_gestante,
    rng,
    probabilidades=None
):
    distribucion = (
        obtener_distribucion_bebes(
            progenitor_a,
            progenitor_b,
            progenitor_gestante
        )
        if probabilidades is None
        else probabilidades
    )

    cantidades = [
        int(cantidad)
        for cantidad, probabilidad in distribucion.items()
        if float(probabilidad) > 0
    ]

    pesos = [
        float(distribucion[cantidad])
        for cantidad in cantidades
    ]

    if not cantidades or sum(pesos) <= 0:
        raise ValueError(
            "La distribución debe tener al menos una probabilidad "
            "mayor que cero."
        )

    cantidad = rng.choices(
        cantidades,
        weights=pesos,
        k=1
    )[0]

    oviparo = es_oviparo(progenitor_gestante)

    # Los huevos no se consideran gemelos idénticos.
    identicos = (
        not oviparo
        and cantidad == 2
        and rng.random() < 0.20
    )

    return cantidad, identicos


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
            return {raza_a: 90.0, raza_b: 10.0}

        return {raza_b: 90.0, raza_a: 10.0}

    return {raza_a: 50.0, raza_b: 50.0}


def calcular_composicion_linajes(progenitor_a, progenitor_b):
    """
    Cada progenitor aporta la mitad de la composición genética.
    """

    def obtener_composicion(progenitor):
        if progenitor["categoria"] == "Linaje mixto":
            return progenitor["composicion_linajes"]

        return {progenitor["categoria"]: 100.0}

    a = obtener_composicion(progenitor_a)
    b = obtener_composicion(progenitor_b)

    resultado = {}

    for linaje, porcentaje in a.items():
        resultado[linaje] = resultado.get(linaje, 0) + porcentaje / 2

    for linaje, porcentaje in b.items():
        resultado[linaje] = resultado.get(linaje, 0) + porcentaje / 2

    return resultado


def elegir_raza_principal(composicion, rng):
    razas = list(composicion.keys())
    pesos = list(composicion.values())

    return rng.choices(
        razas,
        weights=pesos,
        k=1
    )[0]


def heredar_habilidades(raza_principal, composicion, rng):
    habilidades_principales = obtener_habilidades(raza_principal)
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


def generar_bebe(
    raza_a,
    raza_b,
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
        "composicion_linajes": composicion_linajes or {},
        "habilidades": habilidades
    }


def generar_hermanos(
    cantidad,
    identicos,
    raza_a,
    raza_b,
    efecto,
    raza_favorecida,
    rng,
    composicion_linajes=None,
    oviparo=False
):
    if cantidad == 2 and identicos and not oviparo:
        primero = generar_bebe(
            raza_a,
            raza_b,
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

    return [
        generar_bebe(
            raza_a,
            raza_b,
            efecto,
            raza_favorecida,
            rng,
            composicion_linajes
        )
        for _ in range(cantidad)
    ]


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
