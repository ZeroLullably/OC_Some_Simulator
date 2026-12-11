
def calcular_efecto(tipo, rng):
    if tipo == "Efecto arcano":
        return rng.uniform(1.30, 1.50)

    if tipo == "Efecto de linaje":
        return rng.uniform(2.00, 2.50)

    return 1.00
