
from modules.configuracion import obtener_habilidades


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
