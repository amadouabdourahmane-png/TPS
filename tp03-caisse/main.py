NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
LARGEUR = 44
SEUIL_REMISE_10 = 50_000
SEUIL_REMISE_5 = 20_000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 0.01
total_brut = 0
nombre_articles = 0

print("=" * LARGEUR)
print(f"{NOM_BOUTIQUE:^{LARGEUR}}")
print("=" * LARGEUR)
print("Validez un nom d'article vide pour terminer la saisie.")

# Premiere partiee
print(f"{'ARTICLE':<16}{'QTÉ':>4}{'PRIX':>10}{'MONTANT':>12}")
while True:
    article = input("\nNom de l'article : ").strip().upper()
    if not article:
        break
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))
    if prix <= 0 or quantite <= 0:
        print("Prix et quantité doivent être positifs : article ignoré")
        continue
    montant = prix * quantite
    total_brut += montant
    nombre_articles += 1
    print(f"{article:<16}{quantite:>4}{prix:>10}{montant:>12}")

if nombre_articles == 0:
    print("Aucun article saisi : pas de ticket.")
else:
    # Deuxieme partieee
    if total_brut >= SEUIL_REMISE_10:
        taux_remise = TAUX_REMISE_10
    elif total_brut >= SEUIL_REMISE_5:
        taux_remise = TAUX_REMISE_5
    else:
        taux_remise = 0
    remise = round(total_brut * taux_remise)
    net = total_brut - remise

    # Troisieme partie
    while True:
        mode = input("\nMode de paiement (E = espèces, M = mobile, C = crédit) : ")
        mode = mode.strip().upper()
        if mode in ("E", "M", "C"):
            break
        print("Choix invalide : tapez E, M ou C.")

    frais = 0
    message = ""
    match mode:
        case "E":
            mode_texte = "Espèces"
        case "M":
            mode_texte = "Paiement mobile"
            frais = round(net * TAUX_FRAIS_MOBILE)
        case "C":
            mode_texte = "Crédit"
            message = "Montant inscrit au cahier du client."
    net_a_payer = net + frais

    # Recaputilatif
    etiquette_remise = f"Remise ({taux_remise:.0%}) :"
    print()
    print("=" * LARGEUR)
    print(f"{'RÉCAPITULATIF':^{LARGEUR}}")
    print("=" * LARGEUR)
    print(f"{'Articles :':<24}{nombre_articles:>20}")
    print(f"{'Montant brut :':<24}{total_brut:>15} FCFA")
    print(f"{etiquette_remise:<24}{remise:>15} FCFA")
    if mode == "M":
        print(f"{'Frais mobile (1 %) :':<24}{frais:>15} FCFA")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER :':<24}{net_a_payer:>15} FCFA")
    print(f"{'Paiement :':<24}{mode_texte:>20}")
    if message:
        print(message)
    print("=" * LARGEUR)