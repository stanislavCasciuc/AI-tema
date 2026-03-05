"""Script principal – calculul distanței Manhattan."""

from utils.io import citeste_vectori
from src.utils.manhattan import manhattan_manual, manhattan_scipy


def main():
    """Funcția principală care orchestrează citirea și calculul.

    Citește vectorii din fișierul de intrare, calculează distanța
    Manhattan în ambele moduri și compară rezultatele.
    """
    fisier_intrare = "input.txt"

    print(f"Citire vectori din '{fisier_intrare}'...")
    vector1, vector2 = citeste_vectori(fisier_intrare)

    print(f"  Vector 1: {vector1}")
    print(f"  Vector 2: {vector2}")
    print()

    # Calculul manual al distanței Manhattan
    dist_manual = manhattan_manual(vector1, vector2)
    print(f"Distanța Manhattan (calcul manual):  {dist_manual}")

    # Calculul cu scipy.spatial.distance.cityblock
    dist_scipy = manhattan_scipy(vector1, vector2)
    print(f"Distanța Manhattan (scipy cityblock): {dist_scipy}")

    # Verificare că rezultatele coincid
    print()
    if dist_manual == dist_scipy:
        print("Rezultatele sunt identice.")
    else:
        print("ATENȚIE: Rezultatele diferă!")


if __name__ == "__main__":
    main()
