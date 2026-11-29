NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 0.05
LARGEUR = 36

# Premiere partieee
client = input("Nom du client : ").strip().title()
article = input("Nom de l'article : ").strip().upper()
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))
# deuxieme partiee
montant_brut = prix_unitaire * quantite
#la fonction round() arrondit un reel entier le plus proche,ou a un nombre de decimales donné
montant_remise = round(montant_brut * TAUX_REMISE)
net_a_payer = montant_brut - montant_remise

# Troisieme Diff montant
prix_txt = f"{prix_unitaire:_} FCFA".replace("_", " ")
brut_txt = f"{montant_brut:_} FCFA".replace("_", " ")
remise_txt = f"{montant_remise:_} FCFA".replace("_", " ")
net_txt = f"{net_a_payer:_} FCFA".replace("_", " ")

# quatrieme affichage des elements
print("=" * LARGEUR)
print(f"{NOM_BOUTIQUE:^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article :':<16}{article:>20}")
print(f"{'Prix unitaire :':<16}{prix_txt:>20}")
print(f"{'Quantité :':<16}{quantite:>20}")
print(f"{'Montant brut :':<16}{brut_txt:>20}")
print(f"{f'Remise ({TAUX_REMISE * 100:.0f} %) :':<16}{remise_txt:>20}")
print("-" * LARGEUR)
print(f"{'NET À PAYER :':<16}{net_txt:>20}")
print("=" * LARGEUR)
print(f"{'Jazakoumoullahou Khayran !':^{LARGEUR}}")