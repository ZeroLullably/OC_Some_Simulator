from modules.configuracion import obtener_habilidades


# Distribuciones de referencia por linaje (porcentajes).
# Humanoide y ultratumba conservan el perfil del archivo original.
DISTRIBUCIONES_POR_LINAJE = {
    "Linaje humanoide": {1: 98.4, 2: 1.5, 3: 0.1},
    "Linaje feral": {1: 55.0, 2: 30.0, 3: 15.0},
    "Linaje de ultratumba": {1: 98.4, 2: 1.5, 3: 0.1},
    "Linaje marino": {1: 99.5, 2: 0.45, 3: 0.05},
}

# Aumento relativo de las probabilidades de 2 o más bebés
# cuando la persona gestante pertenece al linaje feral.
FACTOR_CAMADA_MULTIPLE_GESTANTE_FERAL = 1.30


def obtener_distribucion_bebes(
    categoria_a,
    categoria_b,
    categoria_gestante
):
    """
    Calcula la distribución (%) según la combinación de linajes.

    Promedia los perfiles de ambos progenitores. Si la persona gestante
    es feral, aumenta 30% el peso relativo de tener 2 o más bebés.
    Finalmente normaliza los porcentajes para que sumen 100%.

    Las razas individuales no intervienen: todas las razas de un mismo
    linaje comparten el mismo perfil.
    """

    perfil_a = DISTRIBUCIONES_POR_LINAJE.get(
        categoria_a,
        DISTRIBUCIONES_POR_LINAJE["Linaje humanoide"]
    )
    perfil_b = DISTRIBUCIONES_POR_LINAJE.get(
        categoria_b,
        DISTRIBUCIONES_POR_LINAJE["Linaje humanoide"]
    )

    cantidades = sorted(set(perfil_a) | set(perfil_b))
    distribucion = {
        cantidad: (
            perfil_a.get(cantidad, 0.0) +
            perfil_b.get(cantidad, 0.0)
        ) / 2
        for cantidad in cantidades
    }

    if categoria_gestante == "Linaje feral":
        for cantidad in distribucion:
            if cantidad > 1:
                distribucion[cantidad] *= (
                    FACTOR_CAMADA_MULTIPLE_GESTANTE_FERAL
                )

    total = sum(distribucion.values())
    if total <= 0:
        return {1: 100.0}

    return {
        cantidad: porcentaje * 100.0 / total
        for cantidad, porcentaje in distribucion.items()
    }


def calcular_numero_bebes(
    categoria_a,
    categoria_b,
    categoria_gestante,
    rng,
    probabilidades=None
):
    """
    Elige la cantidad de bebés con la distribución de la combinación
    de linajes, o con porcentajes personalizados desde el modo Admin.
    """

    distribucion = (
        obtener_distribucion_bebes(
            categoria_a,
            categoria_b,
            categoria_gestante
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
            "La distribución de bebés debe tener al menos "
            "una probabilidad mayor que cero."
        )

    cantidad = rng.choices(
        cantidades,
        weights=pesos,
        k=1
    )[0]

    identicos = cantidad == 2 and rng.random() < 0.20
    return cantidad, identicos


def calcular_composicion(raza_a, raza_b, efecto, raza_favorecida):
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
