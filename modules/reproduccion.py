import math
import random

from modules.configuracion import MODIFICADORES_CATEGORIA
from modules.efectos import calcular_efecto


# --------------------------------------------------
# FERTILIDAD HUMANA
# --------------------------------------------------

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


# --------------------------------------------------
# COMPOSICIÓN GENÉTICA
# --------------------------------------------------

def obtener_composicion_linajes(progenitor):
    if progenitor["categoria"] == "Linaje mixto":
        return progenitor.get("composicion_linajes", {})

    return {
        progenitor["categoria"]: 100.0
    }


def obtener_categoria_principal(progenitor, rng=None):
    """
    Obtiene el linaje con mayor porcentaje genético.

    Si hay empate en el porcentaje más alto, elige
    aleatoriamente entre los linajes empatados.
    """

    composicion = obtener_composicion_linajes(progenitor)

    if not composicion:
        return progenitor["categoria"]

    porcentaje_maximo = max(composicion.values())

    empatados = [
        linaje
        for linaje, porcentaje in composicion.items()
        if math.isclose(
            porcentaje,
            porcentaje_maximo,
            rel_tol=0,
            abs_tol=0.01
        )
    ]

    if len(empatados) == 1:
        return empatados[0]

    if rng is None:
        rng = random

    return rng.choice(empatados)


# --------------------------------------------------
# PROBABILIDADES BASE
# --------------------------------------------------

def probabilidad_feral(progenitor):
    categoria_feral = progenitor.get("categoria_feral")

    if categoria_feral == "Canino":
        raza = progenitor.get("raza")

        return {
            "Lobo": 0.72,
            "Kitsune": 0.677,
            "Perro": 0.70
        }.get(raza, 0.70)

    if categoria_feral == "Felino":
        return 0.74

    if categoria_feral == "Lagomorfo":
        return 0.72

    if categoria_feral == "Otros mamíferos":
        return 0.60

    if categoria_feral == "Aves":
        return 0.70

    if categoria_feral == "Reptiles":
        subcategoria = progenitor.get("subcategoria_reptil")

        return {
            "Pequeño": 0.65,
            "Serpentino": 0.60,
            "Grande": 0.55
        }.get(subcategoria, 0.65)

    return 0.60


def probabilidad_draconica(progenitor):
    """
    Probabilidad base según el tipo de dragón.

    Terrestre y otro dragón:
        Reptil grande promedio.

    Alado:
        Promedio de reptil grande y ave grande.

    Serpentino:
        Reptil serpentino promedio.

    Marino:
        Promedio de reptil grande y linaje acuático.
    """

    razas = progenitor.get("razas_por_linaje", {})

    raza = razas.get(
        "Linaje dracónico",
        progenitor.get("raza", "")
    )

    reptil_grande = 0.55
    ave_grande = 0.70
    reptil_serpentino = 0.60
    linaje_acuatico = 0.30

    probabilidades = {
        "Dragón alado": (
            reptil_grande + ave_grande
        ) / 2,

        "Dragón serpentino": reptil_serpentino,

        "Dragón marino": (
            reptil_grande + linaje_acuatico
        ) / 2,

        "Dragón terrestre": reptil_grande,

        "Otro dragón": reptil_grande
    }

    return probabilidades.get(
        raza,
        reptil_grande
    )


def probabilidad_simple(progenitor, edad):
    categoria = progenitor["categoria"]

    if categoria == "Linaje humanoide":
        return fertilidad_humana(edad)

    if categoria == "Linaje feral":
        return probabilidad_feral(progenitor)

    if categoria == "Linaje de ultratumba":
        return 0.06

    if categoria == "Linaje marino":
        return 0.30

    if categoria == "Linaje dracónico":
        return probabilidad_draconica(progenitor)

    return 0.0


def probabilidad_base(progenitor, edad):
    """
    Para linajes mixtos, calcula un promedio ponderado
    según la composición genética.
    """

    if progenitor["categoria"] != "Linaje mixto":
        return probabilidad_simple(progenitor, edad)

    composicion = progenitor.get("composicion_linajes", {})

    total = 0.0

    for linaje, porcentaje in composicion.items():
        copia = dict(progenitor)
        copia["categoria"] = linaje

        total += (
            probabilidad_simple(copia, edad)
            * porcentaje / 100.0
        )

    return total


# --------------------------------------------------
# MODIFICADORES
# --------------------------------------------------

def obtener_modificador(progenitor):
    if progenitor["categoria"] != "Linaje mixto":
        return MODIFICADORES_CATEGORIA.get(
            progenitor["categoria"],
            1.0
        )

    composicion = progenitor.get("composicion_linajes", {})

    return sum(
        MODIFICADORES_CATEGORIA.get(linaje, 1.0)
        * porcentaje / 100.0
        for linaje, porcentaje in composicion.items()
    )


# --------------------------------------------------
# CICLOS REPRODUCTIVOS
# --------------------------------------------------

def obtener_oportunidades(categoria, meses, mes_inicio):
    """
    Devuelve los meses en los que puede ocurrir una concepción
    según el ciclo reproductivo del linaje.
    """

    oportunidades = []

    for i in range(meses):
        mes_calendario = ((mes_inicio - 1 + i) % 12) + 1

        if categoria in [
            "Linaje humanoide",
            "Linaje dracónico"
        ]:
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


def obtener_oportunidades_progenitor(
    progenitor,
    meses,
    mes_inicio,
    rng=None
):
    """
    En un linaje mixto se utiliza el ciclo del linaje
    con mayor porcentaje genético.

    Si hay empate en el porcentaje más alto, se selecciona
    aleatoriamente uno de los linajes empatados.
    """

    categoria = obtener_categoria_principal(
        progenitor,
        rng
    )

    return obtener_oportunidades(
        categoria,
        meses,
        mes_inicio
    )


# --------------------------------------------------
# SIMULACIÓN DE CONCEPCIÓN
# --------------------------------------------------

def calcular_concepcion(
    progenitor_gestante,
    progenitor_otro,
    edad_gestante,
    meses_intento,
    mes_inicio,
    efecto,
    rng
):
    oportunidades = obtener_oportunidades_progenitor(
        progenitor_gestante,
        meses_intento,
        mes_inicio,
        rng
    )

    modificador_a = obtener_modificador(progenitor_gestante)
    modificador_b = obtener_modificador(progenitor_otro)

    modificador_pareja = math.sqrt(
        modificador_a * modificador_b
    )

    multiplicador_efecto = calcular_efecto(
        efecto,
        rng
    )

    probabilidad = probabilidad_base(
        progenitor_gestante,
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
