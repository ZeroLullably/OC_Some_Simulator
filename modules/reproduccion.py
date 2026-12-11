
import math

from modules.configuracion import MODIFICADORES_CATEGORIA
from modules.efectos import calcular_efecto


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
