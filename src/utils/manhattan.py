"""Funcții pentru calculul distanței Manhattan."""

from scipy.spatial.distance import cityblock


def manhattan_manual(vector1, vector2):
    """Calculează distanța Manhattan manual: d = Σ|v1_i - v2_i|.

    Parcurge elementele vectorilor și sumează diferențele absolute.

    Args:
        vector1 (list[float]): Primul vector numeric.
        vector2 (list[float]): Al doilea vector numeric.

    Returns:
        float: Distanța Manhattan calculată manual.

    Raises:
        ValueError: Dacă vectorii au dimensiuni diferite.
    """
    if len(vector1) != len(vector2):
        raise ValueError("Vectorii trebuie să aibă aceeași dimensiune.")

    distanta = 0.0
    for v1, v2 in zip(vector1, vector2):
        distanta += abs(v1 - v2)

    return distanta


def manhattan_scipy(vector1, vector2):
    """Calculează distanța Manhattan folosind scipy.cityblock().

    Foloseste funcția optimizată cityblock() din scipy.spatial.distance.

    Args:
        vector1 (list[float]): Primul vector numeric.
        vector2 (list[float]): Al doilea vector numeric.

    Returns:
        float: Distanța Manhattan calculată cu scipy.
    """
    return cityblock(vector1, vector2)
