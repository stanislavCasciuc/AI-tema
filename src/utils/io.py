"""Funcții utilitare pentru citirea datelor de intrare."""


def citeste_vectori(cale_fisier):
    """Citește doi vectori (câte unul pe linie) dintr-un fișier text.

    Fiecare linie conține valori numerice separate prin spații.

    Args:
        cale_fisier (str): Calea către fișierul de intrare.

    Returns:
        tuple[list[float], list[float]]: Cei doi vectori citiți.

    Raises:
        ValueError: Dacă fișierul nu are exact 2 linii sau
            dacă vectorii au dimensiuni diferite.
    """
    with open(cale_fisier, "r") as f:
        linii = [linie.strip() for linie in f.readlines() if linie.strip()]

    if len(linii) != 2:
        raise ValueError(
            f"Fișierul trebuie să conțină exact 2 linii. "
            f"S-au găsit {len(linii)}."
        )

    vector1 = [float(x) for x in linii[0].split()]
    vector2 = [float(x) for x in linii[1].split()]

    if len(vector1) != len(vector2):
        raise ValueError(
            f"Dimensiuni diferite: {len(vector1)} vs {len(vector2)}."
        )

    return vector1, vector2
