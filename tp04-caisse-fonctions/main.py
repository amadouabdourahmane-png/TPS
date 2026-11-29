"""Caisse d'une boutique : saisie des articles, remise, paiement et ticket."""

NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
LARGEUR = 44
SEUIL_REMISE_10 = 50_000
SEUIL_REMISE_5 = 20_000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 0.01


# Premiere partie des fonctions de calculs
def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise (0.10, 0.05 ou 0) selon le montant brut."""
    if montant >= SEUIL_REMISE_10:
        return TAUX_REMISE_10
    if montant >= SEUIL_REMISE_5:
        return TAUX_REMISE_5
    return 0.0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs, arrondie à l'entier le plus proche."""
    return round(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais en francs : 1 % du net en paiement mobile, 0 sinon."""
    if mode == "M":
        return round(net * TAUX_FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:_}".replace("_", " ") + " FCFA"


def nom_mode_paiement(mode: str) -> str:
    """Renvoie le libellé du mode de paiement (E, M ou C)."""
    if mode == "E":
        return "Espèces"
    if mode == "M":
        return "Paiement mobile"
    return "Crédit"


# Deuxieme partie des fonctions de saisie et d'affichage
def saisir_entier_positif(message: str) -> int:
    """Demande un entier, redemandé tant qu'il n'est pas strictement positif."""
    while True:
        valeur = int(input(message))
        if valeur > 0:
            return valeur
        print("La valeur doit être strictement positive.")


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie E, M ou C."""
    while True:
        mode = input("\nMode de paiement (E = espèces, M = mobile, C = crédit) : ")
        mode = mode.strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Choix invalide : tapez E, M ou C.")


def afficher_entete() -> None:
    """Affiche l'en-tête du ticket."""
    print("=" * LARGEUR)
    print(f"{NOM_BOUTIQUE:^{LARGEUR}}")
    print("=" * LARGEUR)
    print("Validez un nom d'article vide pour terminer la saisie.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket : article, quantité, prix, montant."""
    montant = quantite * prix_unitaire
    print(f"{article:<16}{quantite:>4}{prix_unitaire:>10}{montant:>12}")


def afficher_recapitulatif(
    nombre_articles: int,
    montant_brut: int,
    taux_remise: float,
    remise: int,
    frais: int,
    net_a_payer: int,
    mode: str,
) -> None:
    """Affiche le bas du ticket : brut, remise, frais, net et mode de paiement."""
    etiquette_remise = f"Remise ({taux_remise:.0%}) :"
    print()
    print("=" * LARGEUR)
    print(f"{'RÉCAPITULATIF':^{LARGEUR}}")
    print("=" * LARGEUR)
    print(f"{'Articles :':<24}{nombre_articles:>20}")
    print(f"{'Montant brut :':<24}{formater_montant(montant_brut):>20}")
    print(f"{etiquette_remise:<24}{formater_montant(remise):>20}")
    if mode == "M":
        print(f"{'Frais mobile (1 %) :':<24}{formater_montant(frais):>20}")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER :':<24}{formater_montant(net_a_payer):>20}")
    print(f"{'Paiement :':<24}{nom_mode_paiement(mode):>20}")
    if mode == "C":
        print("Montant inscrit au cahier du client.")
    print("=" * LARGEUR)


# Troisieme partie entrée au  programme principal.
def main() -> None:
    """Enchaîne la saisie des articles, les calculs et l'affichage du ticket."""
    afficher_entete()
    total_brut = 0
    nombre_articles = 0

    while True:
        article = input("\nNom de l'article : ").strip().upper()
        if not article:
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(article, quantite, prix)
        total_brut += prix * quantite
        nombre_articles += 1

    if nombre_articles == 0:
        print("Aucun article saisi : pas de ticket.")
        return

    taux_remise = calculer_taux_remise(total_brut)
    remise = calculer_remise(total_brut)
    net = total_brut - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    afficher_recapitulatif(
        nombre_articles, total_brut, taux_remise, remise, frais, net + frais, mode
    )


if __name__ == "__main__":
    main()