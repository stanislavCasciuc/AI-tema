"""
Modul pentru calculul distanței Manhattan între doi vectori.

Distanța Manhattan (sau distanța L1 / city block) între doi vectori
u = (u1, u2, ..., un) și v = (v1, v2, ..., vn) este definită ca:
    d(u, v) = |u1 - v1| + |u2 - v2| + ... + |un - vn|
"""

from scipy.spatial.distance import cityblock


def citeste_vectori(cale_fisier):
    """
    Citește doi vectori dintr-un fișier text.

    Fișierul trebuie să conțină exact două linii, fiecare linie
    reprezentând un vector cu valori numerice separate prin spații.

    Parametri:
        cale_fisier (str): Calea către fișierul de intrare.

    Returnează:
        tuple: O pereche (vector1, vector2), unde fiecare vector
               este o listă de numere reale (float).

    Excepții:
        ValueError: Dacă fișierul nu conține exact 2 linii nevide
                    sau dacă vectorii au dimensiuni diferite.
    """
    with open(cale_fisier, "r") as f:
        linii = [linie.strip() for linie in f.readlines() if linie.strip()]

    if len(linii) != 2:
        raise ValueError(
            f"Fișierul trebuie să conțină exact 2 linii cu vectori. "
            f"S-au găsit {len(linii)} linii."
        )

    vector1 = [float(x) for x in linii[0].split()]
    vector2 = [float(x) for x in linii[1].split()]

    if len(vector1) != len(vector2):
        raise ValueError(
            f"Vectorii trebuie să aibă aceeași dimensiune. "
            f"Vector 1 are {len(vector1)} elemente, "
            f"vector 2 are {len(vector2)} elemente."
        )

    return vector1, vector2


def manhattan_manual(vector1, vector2):
    """
    Calculează distanța Manhattan între doi vectori în mod manual.

    Formula: d = Σ |v1_i - v2_i| pentru i de la 0 la n-1

    Parametri:
        vector1 (list[float]): Primul vector numeric.
        vector2 (list[float]): Al doilea vector numeric.

    Returnează:
        float: Distanța Manhattan calculată manual.

    Excepții:
        ValueError: Dacă vectorii au dimensiuni diferite.
    """
    if len(vector1) != len(vector2):
        raise ValueError("Vectorii trebuie să aibă aceeași dimensiune.")

    distanta = 0.0
    for v1, v2 in zip(vector1, vector2):
        distanta += abs(v1 - v2)

    return distanta


def manhattan_scipy(vector1, vector2):
    """
    Calculează distanța Manhattan între doi vectori folosind
    funcția cityblock() din pachetul scipy.spatial.distance.

    Parametri:
        vector1 (list[float]): Primul vector numeric.
        vector2 (list[float]): Al doilea vector numeric.

    Returnează:
        float: Distanța Manhattan calculată cu scipy.
    """
    return cityblock(vector1, vector2)
