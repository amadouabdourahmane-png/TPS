"""Suivi du stock d'une boutique : affichage, calculs, ventes et ajouts."""

LARGEUR = 50
SEUIL_COMMANDE = 5

type Article = tuple[str, int, int]


# Premiere partie : données et affichage
def creer_stock_initial() -> list[Article]:
    """Renvoie le stock de départ : une liste d'articles (nom, prix, quantité)."""
    return [
        ("Sucre 1 kg", 850, 40),
        ("Riz 25 kg", 14500, 12),
        ("Huile 1 L", 1200, 3),
        ("Lait en poudre", 2500, 25),
        ("Savon", 300, 60),
        ("Spaghetti", 450, 4),
        ("Thé vert", 200, 80),
    ]

def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées, avec la valeur de chaque ligne."""
    print("-" * LARGEUR)
    print(f"{'N°':>3}  {'Article':<18}{'Prix':>9}{'Qté':>6}{'Valeur':>12}")
    print("-" * LARGEUR)
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        print(f"{numero:>3}  {nom:<18}{prix:>9}{quantite:>6}{prix * quantite:>12}")
    print("-" * LARGEUR)


# Deuxieme partie calculs
def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for _, prix, quantite in stock:
        total += prix * quantite
    return total

def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    noms: list[str] = []
    for nom, _, quantite in stock:
        if quantite < seuil:
            noms.append(nom)
    return noms

def valeur_article(article: Article) -> int:
    """Renvoie la valeur d'une ligne de stock : prix multiplié par quantité."""
    return article[1] * article[2]

def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite.

    Le stock reçu n'est pas modifié.
    """
    return sorted(stock, key=valeur_article, reverse=True)

def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (casse ignorée), ou None."""
    for position, (nom_article, _, _) in enumerate(stock):
        if nom_article.lower() == nom.strip().lower():
            return position
    return None

# Troisieme partie modifications.
def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock, sauf si un article du même nom existe déjà.

    Modifie la liste reçue.
    """
    if chercher(stock, article[0]) is None:
        stock.append(article)

def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Enregistre la vente d'une quantité d'un article.

    Modifie la liste reçue : le tuple de l'article est remplacé par un nouveau
    tuple dont la quantité est diminuée. Renvoie True si la vente a eu lieu,
    False si l'article est inconnu ou si la quantité demandée est invalide ou
    supérieure à celle en stock.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix, en_stock = stock[position]
    if quantite <= 0 or quantite > en_stock:
        return False
    stock[position] = (nom_article, prix, en_stock - quantite)
    return True


# Quatrieme partie  programme principal.
def traiter_vente(stock: list[Article]) -> None:
    """Demande l'article et la quantité vendue, puis enregistre la vente."""
    nom = input("Nom de l'article : ").strip()
    quantite = int(input("Quantité vendue : "))
    if vendre(stock, nom, quantite):
        print("Vente enregistrée.")
    else:
        print("Vente impossible : article inconnu ou quantité invalide.")

def traiter_ajout(stock: list[Article]) -> None:
    """Demande les informations d'un nouvel article et l'ajoute au stock."""
    nom = input("Nom de l'article : ").strip()
    if not nom:
        print("Le nom ne peut pas être vide.")
        return
    if chercher(stock, nom) is not None:
        print("Cet article existe déjà dans le stock.")
        return
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité en stock : "))
    ajouter_article(stock, (nom, prix, quantite))
    print("Article ajouté.")

def main() -> None:
    """Affiche le menu du stock et traite les choix de l'utilisateur."""
    stock = creer_stock_initial()
    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                afficher_stock(stock)
                print(f"Valeur totale du stock : {valeur_totale(stock)} FCFA")
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                a_commander = articles_a_commander(stock, SEUIL_COMMANDE)
                if a_commander:
                    print(f"À commander (quantité < {SEUIL_COMMANDE}) :")
                    print(", ".join(a_commander))
                else:
                    print("Aucun article à commander.")
            case "4":
                traiter_vente(stock)
            case "5":
                traiter_ajout(stock)
            case "0":
                print("Fin du programme.")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3, 4, 5 ou 0.")
if __name__ == "__main__":
    main()