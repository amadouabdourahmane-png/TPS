"""Analyse des ventes de la semaine d'une boutique."""

type Vente = tuple[str, str, str, int, int]

def creer_ventes() -> list[Vente]:
    """Renvoie les ventes : (jour, client, article, quantité, prix unitaire)."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]

# Premiere partie : dictionnaires
def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""

    raise NotImplementedError
def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""

    raise NotImplementedError
def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée et sans doublon de ses articles."""
    raise NotImplementedError

# Deuxieme partie pour les ensembles
def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    raise NotImplementedError

def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    raise NotImplementedError

# Troisieme partie pour compréhensions
def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    raise NotImplementedError


# Quatrieme partie pour entréer dans le programme principal.
def main() -> None:
    """Affiche le chiffre d'affaires, le meilleur client et les clients fidèles."""
    raise NotImplementedError


if __name__ == "__main__":
    main()