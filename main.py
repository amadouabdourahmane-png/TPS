universite = "Université Islamique du Niger"
annee = "2026-2027"

print("=" * 44)
print("Gestion des inscriptions et des résultats")
print(universite)
print("Année universitaire", annee)
print("=" * 44)


UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
LARGEUR = 44

print("=" * LARGEUR)
print("Gestion des inscriptions et des résultats")
print(UNIVERSITE)
print(f"Année universitaire {ANNEE}")
print("=" * LARGEUR)

nom = input("Nom et prénom de l'étudiant : ").strip().title()
matricule = input("Matricule : ").strip().upper()
module = input("Module : ").strip()

note_cc = float(input("Note de contrôle continu : "))
note_projet = float(input("Note de projet : "))
note_examen = float(input("Note d'examen : "))

moyenne = note_cc * POIDS_CC + note_projet * POIDS_PROJET + note_examen * POIDS_EXAMEN

print()
print("-" * LARGEUR)
print(f"Étudiant : {nom}")
print(f"Matricule : {matricule}")
print(f"Module    : {module}")
print("-" * LARGEUR)
print(f"{'Contrôle continu':<20}{POIDS_CC:>6.0%}{note_cc:>10.2f}")
print(f"{'Projet':<20}{POIDS_PROJET:>6.0%}{note_projet:>10.2f}")
print(f"{'Examen final':<20}{POIDS_EXAMEN:>6.0%}{note_examen:>10.2f}")
print("-" * LARGEUR)
print(f"{'Moyenne du module':<26}{moyenne:>10.2f} / 20")
print("=" * LARGEUR)


UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 44

print("=" * LARGEUR)
print("Gestion des inscriptions et des résultats")
print(UNIVERSITE)
print(f"Année universitaire {ANNEE}")
print("=" * LARGEUR)

while True:
    print()
    print("1. Saisir les notes d'un étudiant")
    print("2. Afficher le barème des mentions")
    print("0. Quitter")
    choix = input("Votre choix : ").strip()

    match choix:
        case "1":
            nom = input("Nom et prénom de l'étudiant : ").strip().title()
            matricule = input("Matricule : ").strip().upper()
            module = input("Module : ").strip()

            while True:
                note_cc = float(input("Note de contrôle continu : "))
                if 0 <= note_cc <= 20:
                    break
                print("La note doit être comprise entre 0 et 20.")

            while True:
                note_projet = float(input("Note de projet : "))
                if 0 <= note_projet <= 20:
                    break
                print("La note doit être comprise entre 0 et 20.")

            while True:
                note_examen = float(input("Note d'examen : "))

                if 0 <= note_examen <= 20:
                    break
                print("La note doit être comprise entre 0 et 20.")

            moyenne = (
                note_cc * POIDS_CC
                + note_projet * POIDS_PROJET
                + note_examen * POIDS_EXAMEN
            )

            if moyenne >= 18:
                mention = "Excellent"
            elif moyenne >= 16:
                mention = "Très bien"
            elif moyenne >= 14:
                mention = "Bien"
            elif moyenne >= 12:
                mention = "Assez bien"
            elif moyenne >= 10:
                mention = "Passable"
            else:
                mention = "Insuffisant"

            if moyenne >= SEUIL_VALIDATION:
                decision = "Validé"
            elif moyenne >= SEUIL_RATTRAPAGE:
                decision = "Rattrapage"
            else:
                decision = "Ajourné"

            print()
            print("-" * LARGEUR)
            print(f"Étudiant : {nom}")
            print(f"Matricule : {matricule}")
            print(f"Module    : {module}")
            print("-" * LARGEUR)
            print(f"{'Contrôle continu':<20}{POIDS_CC:>6.0%}{note_cc:>10.2f}")
            print(f"{'Projet':<20}{POIDS_PROJET:>6.0%}{note_projet:>10.2f}")
            print(f"{'Examen final':<20}{POIDS_EXAMEN:>6.0%}{note_examen:>10.2f}")
            print("-" * LARGEUR)
            print(f"{'Moyenne du module':<26}{moyenne:>10.2f} / 20")
            print(f"{'Mention':<26}{mention:>10}")
            print(f"{'Décision':<26}{decision:>10}")
            print("=" * LARGEUR)

        case "2":
            print()
            print("Barème des mentions")
            print(" 18 et plus      : Excellent")
            print(" de 16 à 18      : Très bien")
            print(" de 14 à 16      : Bien")
            print(" de 12 à 14      : Assez bien")
            print(" de 10 à 12      : Passable")
            print(" moins de 10     : Insuffisant")

        case "0":
            print("Fin du programme. Jazakoumoullahou Khayran !")
            break

        case _:
            print("Choix invalide : tapez 1, 2 ou 0.")


"""Application de scolarité de l'UIN — étape 4 : découpage en fonctions."""

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
NOTE_MIN = 0
NOTE_MAX = 20
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 44


def calculer_moyenne(note_cc: float, note_projet: float, note_examen: float) -> float:
    """Renvoie la moyenne pondérée d'un module."""
    return note_cc * POIDS_CC + note_projet * POIDS_PROJET + note_examen * POIDS_EXAMEN


def determiner_mention(moyenne: float) -> str:
    """Renvoie la mention correspondant à une moyenne sur 20."""
    if moyenne >= 18:
        return "Excellent"
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"

    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"


def determiner_decision(moyenne: float) -> str:
    """Renvoie la décision du jury : Validé, Rattrapage ou Ajourné."""
    if moyenne >= SEUIL_VALIDATION:
        return "Validé"
    if moyenne >= SEUIL_RATTRAPAGE:
        return "Rattrapage"
    return "Ajourné"


def saisir_note(libelle: str) -> float:
    """Demande une note comprise entre NOTE_MIN et NOTE_MAX et la renvoie."""
    while True:
        note = float(input(f"{libelle} : "))
        if NOTE_MIN <= note <= NOTE_MAX:
            return note
        print(f"La note doit être comprise entre {NOTE_MIN} et {NOTE_MAX}.")


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE}")
    print("=" * LARGEUR)


def afficher_releve(
    nom: str,
    matricule: str,
    module: str,
    note_cc: float,
    note_projet: float,
    note_examen: float,
) -> None:
    """Affiche le relevé d'un étudiant pour un module."""
    moyenne = calculer_moyenne(note_cc, note_projet, note_examen)

    print()
    print("-" * LARGEUR)
    print(f"Étudiant : {nom}")
    print(f"Matricule : {matricule}")
    print(f"Module    : {module}")
    print("-" * LARGEUR)
    print(f"{'Contrôle continu':<20}{POIDS_CC:>6.0%}{note_cc:>10.2f}")
    print(f"{'Projet':<20}{POIDS_PROJET:>6.0%}{note_projet:>10.2f}")
    print(f"{'Examen final':<20}{POIDS_EXAMEN:>6.0%}{note_examen:>10.2f}")
    print("-" * LARGEUR)
    print(f"{'Moyenne du module':<26}{moyenne:>10.2f} / 20")
    print(f"{'Mention':<26}{determiner_mention(moyenne):>10}")
    print(f"{'Décision':<26}{determiner_decision(moyenne):>10}")
    print("=" * LARGEUR)


def afficher_bareme() -> None:
    """Affiche le barème des mentions."""
    print()
    print("Barème des mentions")
    print(" 18 et plus      : Excellent")

    print(" de 16 à 18      : Très bien")
    print(" de 14 à 16      : Bien")
    print(" de 12 à 14      : Assez bien")
    print(" de 10 à 12      : Passable")
    print(" moins de 10     : Insuffisant")


def traiter_etudiant() -> None:
    """Saisit l'identité et les notes d'un étudiant, puis affiche son relevé."""
    nom = input("Nom et prénom de l'étudiant : ").strip().title()
    matricule = input("Matricule : ").strip().upper()
    module = input("Module : ").strip()

    note_cc = saisir_note("Note de contrôle continu")
    note_projet = saisir_note("Note de projet")
    note_examen = saisir_note("Note d'examen")

    afficher_releve(nom, matricule, module, note_cc, note_projet, note_examen)


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    afficher_entete()

    while True:
        print()
        print("1. Saisir les notes d'un étudiant")
        print("2. Afficher le barème des mentions")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                traiter_etudiant()
            case "2":
                afficher_bareme()
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2 ou 0.")


if __name__ == "__main__":
    main()


"""Application de scolarité de l'UIN — étape 5 : résultats d'une promotion."""

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
MODULE = "Programmation Python"
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
NOTE_MIN = 0
NOTE_MAX = 20
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 66

type Resultat = tuple[str, str, float]


def calculer_moyenne(note_cc: float, note_projet: float, note_examen: float) -> float:
    """Renvoie la moyenne pondérée d'un module."""
    return note_cc * POIDS_CC + note_projet * POIDS_PROJET + note_examen * POIDS_EXAMEN


def determiner_mention(moyenne: float) -> str:
    """Renvoie la mention correspondant à une moyenne sur 20."""
    if moyenne >= 18:
        return "Excellent"
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"


def determiner_decision(moyenne: float) -> str:
    """Renvoie la décision du jury : Validé, Rattrapage ou Ajourné."""
    if moyenne >= SEUIL_VALIDATION:
        return "Validé"
    if moyenne >= SEUIL_RATTRAPAGE:
        return "Rattrapage"
    return "Ajourné"


def extraire_moyenne(resultat: Resultat) -> float:
    """Renvoie la moyenne contenue dans un résultat."""
    return resultat[2]


def classer(promotion: list[Resultat]) -> list[Resultat]:
    """Renvoie une nouvelle liste, triée de la meilleure moyenne à la plus faible."""
    return sorted(promotion, key=extraire_moyenne, reverse=True)


def calculer_moyenne_classe(promotion: list[Resultat]) -> float:
    """Renvoie la moyenne générale d'une promotion non vide."""
    total = 0.0
    for _, _, moyenne in promotion:
        total += moyenne
    return total / len(promotion)


def compter_decisions(promotion: list[Resultat]) -> tuple[int, int, int]:
    """Renvoie le nombre d'étudiants validés, en rattrapage et ajournés."""
    valides = 0
    rattrapages = 0
    ajournes = 0
    for _, _, moyenne in promotion:
        match determiner_decision(moyenne):
            case "Validé":
                valides += 1
            case "Rattrapage":
                rattrapages += 1
            case _:
                ajournes += 1
    return valides, rattrapages, ajournes


def creer_promotion_exemple() -> list[Resultat]:
    """Renvoie quelques résultats, pour essayer l'application sans tout saisir."""
    return [
        ("UIN-2024-0137", "Adam Moussa Salima", 13.5),
        ("UIN-2024-0092", "Kader Seyni", 9.3),
        ("UIN-2024-0021", "Sita Halidou Aïcha", 18.5),
        ("UIN-2024-0158", "Yacouba Tanko", 6.4),
        ("UIN-2024-0075", "Hama Maliki Rakiatou", 11.2),
        ("UIN-2023-0210", "Abdoul Aziz Moussa", 15.8),
    ]


def saisir_note(libelle: str) -> float:
    """Demande une note comprise entre NOTE_MIN et NOTE_MAX et la renvoie."""
    while True:
        note = float(input(f"{libelle} : "))
        if NOTE_MIN <= note <= NOTE_MAX:
            return note
        print(f"La note doit être comprise entre {NOTE_MIN} et {NOTE_MAX}.")


def saisir_resultat() -> Resultat:
    """Saisit l'identité et les notes d'un étudiant, et renvoie son résultat."""
    nom = input("Nom et prénom de l'étudiant : ").strip().title()
    matricule = input("Matricule : ").strip().upper()
    note_cc = saisir_note("Note de contrôle continu")

    note_projet = saisir_note("Note de projet")
    note_examen = saisir_note("Note d'examen")
    return matricule, nom, calculer_moyenne(note_cc, note_projet, note_examen)


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE} - Module : {MODULE}")
    print("=" * LARGEUR)


def afficher_classement(promotion: list[Resultat]) -> None:
    """Affiche les résultats de la promotion, du premier au dernier."""
    print()
    print(f"{'Rang':<6}{'Matricule':<15}{'Nom':<22}{'Moyenne':>8} {'Mention'}")
    print("-" * LARGEUR)
    for rang, (matricule, nom, moyenne) in enumerate(classer(promotion), start=1):
        mention = determiner_mention(moyenne)
        print(f"{rang:<6}{matricule:<15}{nom:<22}{moyenne:>8.2f} {mention}")


def afficher_statistiques(promotion: list[Resultat]) -> None:
    """Affiche l'effectif, la moyenne de classe, les extrêmes et les décisions."""
    classement = classer(promotion)
    _, meilleur_nom, meilleure_moyenne = classement[0]
    _, dernier_nom, derniere_moyenne = classement[-1]
    valides, rattrapages, ajournes = compter_decisions(promotion)

    print()
    print(f"Effectif              : {len(promotion)}")
    print(f"Moyenne de la classe : {calculer_moyenne_classe(promotion):.2f}")
    print(f"Meilleure moyenne     : {meilleure_moyenne:.2f} ({meilleur_nom})")
    print(f"Moyenne la plus basse : {derniere_moyenne:.2f} ({dernier_nom})")
    print(f"Validés               : {valides}")
    print(f"Rattrapages           : {rattrapages}")
    print(f"Ajournés              : {ajournes}")
    print(f"Taux de réussite      : {valides / len(promotion):.1%}")


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    promotion = creer_promotion_exemple()
    afficher_entete()

    while True:
        print()
        print("1. Ajouter un étudiant")
        print("2. Afficher le classement")
        print("3. Afficher les statistiques")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                resultat = saisir_resultat()
                promotion.append(resultat)
                _, nom, moyenne = resultat
                print(f"{nom} : {moyenne:.2f} ({determiner_decision(moyenne)})")
            case "2":
                afficher_classement(promotion)
            case "3":
                afficher_statistiques(promotion)
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez 1, 2, 3 ou 0.")


if __name__ == "__main__":
    main()


"""Application de scolarité de l'UIN — étape 6 : notes par module et contrôle des
inscriptions."""

UNIVERSITE = "Université Islamique du Niger"
ANNEE = "2026-2027"
SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 7
LARGEUR = 62
COEFFICIENTS = {
    "Programmation Python": 4,
    "SGBDR Oracle": 3,
    "Recherche opérationnelle": 3,
}

type Inscription = tuple[str, str]
type Fiches = dict[str, dict[str, str]]
type Notes = dict[str, dict[str, float]]


def determiner_mention(moyenne: float) -> str:
    """Renvoie la mention correspondant à une moyenne sur 20."""
    if moyenne >= 18:
        return "Excellent"
    if moyenne >= 16:
        return "Très bien"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"


def determiner_decision(moyenne: float) -> str:
    """Renvoie la décision du jury : Validé, Rattrapage ou Ajourné."""
    if moyenne >= SEUIL_VALIDATION:
        return "Validé"
    if moyenne >= SEUIL_RATTRAPAGE:
        return "Rattrapage"
    return "Ajourné"


def calculer_moyenne_generale(notes_etudiant: dict[str, float]) -> float:
    """Renvoie la moyenne des modules notés, pondérée par leurs coefficients."""
    points = sum(note * COEFFICIENTS[module] for module, note in notes_etudiant.items())
    total_coefficients = sum(COEFFICIENTS[module] for module in notes_etudiant)
    return points / total_coefficients


def classer(notes: Notes) -> list[tuple[str, float]]:
    """Renvoie les couples (matricule, moyenne générale), du meilleur au plus faible."""
    moyennes = {
        matricule: calculer_moyenne_generale(notes_etudiant)
        for matricule, notes_etudiant in notes.items()
    }
    return sorted(moyennes.items(), key=lambda couple: couple[1], reverse=True)


def regrouper_par_filiere(etudiants: Fiches) -> dict[str, list[str]]:
    """Renvoie, pour chaque filière, la liste triée des noms de ses étudiants."""
    groupes: dict[str, list[str]] = {}
    for fiche in etudiants.values():
        filiere = fiche["filiere"]
        if filiere not in groupes:
            groupes[filiere] = []
        groupes[filiere].append(fiche["nom"])
    return {filiere: sorted(noms) for filiere, noms in groupes.items()}


def trouver_doublons(inscriptions: list[Inscription]) -> set[Inscription]:
    """Renvoie les inscriptions qui figurent plus d'une fois dans la liste."""
    deja_vues: set[Inscription] = set()
    doublons: set[Inscription] = set()
    for inscription in inscriptions:
        if inscription in deja_vues:
            doublons.add(inscription)
        deja_vues.add(inscription)
    return doublons


def trouver_notes_manquantes(
    inscriptions: list[Inscription], notes: Notes
) -> set[Inscription]:
    """Renvoie les inscriptions pour lesquelles aucune note n'est enregistrée."""
    notees = {
        (matricule, module)
        for matricule, notes_etudiant in notes.items()
        for module in notes_etudiant
    }
    return set(inscriptions) - notees


def creer_etudiants_exemple() -> Fiches:
    """Renvoie les fiches de quelques étudiants."""
    return {
        "UIN-2024-0137": {"nom": "Adam Moussa Salima", "filiere": "Informatique"},
        "UIN-2024-0092": {"nom": "Kader Seyni", "filiere": "Télécommunications"},
        "UIN-2024-0021": {"nom": "Sita Halidou Aïcha", "filiere": "Informatique"},
        "UIN-2024-0158": {"nom": "Yacouba Tanko", "filiere": "Informatique"},
        "UIN-2024-0075": {
            "nom": "Hama Maliki Rakiatou",
            "filiere": "Télécommunications",
        },
        "UIN-2023-0210": {"nom": "Abdoul Aziz Moussa", "filiere": "Informatique"},
    }


def creer_notes_exemple() -> Notes:
    """Renvoie des notes fictives ; un étudiant n'a pas été noté dans un module."""
    return {
        "UIN-2024-0137": {
            "Programmation Python": 13.5,
            "SGBDR Oracle": 12.0,
            "Recherche opérationnelle": 14.5,
        },
        "UIN-2024-0092": {
            "Programmation Python": 9.3,
            "SGBDR Oracle": 11.0,
            "Recherche opérationnelle": 8.5,
        },
        "UIN-2024-0021": {
            "Programmation Python": 18.5,
            "SGBDR Oracle": 16.0,
            "Recherche opérationnelle": 17.5,
        },
        "UIN-2024-0158": {"Programmation Python": 6.4, "SGBDR Oracle": 7.5},
        "UIN-2024-0075": {
            "Programmation Python": 11.2,
            "SGBDR Oracle": 13.0,
            "Recherche opérationnelle": 10.5,
        },
        "UIN-2023-0210": {
            "Programmation Python": 15.8,
            "SGBDR Oracle": 14.0,
            "Recherche opérationnelle": 12.5,
        },
    }


def creer_inscriptions_exemple(etudiants: Fiches) -> list[Inscription]:
    """Inscrit chaque étudiant à chaque module, avec une inscription saisie deux fois."""
    inscriptions = [
        (matricule, module) for matricule in etudiants for module in COEFFICIENTS
    ]
    inscriptions.append(("UIN-2024-0092", "SGBDR Oracle"))
    return inscriptions


def afficher_entete() -> None:
    """Affiche le bandeau d'accueil de l'application."""
    print("=" * LARGEUR)
    print("Gestion des inscriptions et des résultats")
    print(UNIVERSITE)
    print(f"Année universitaire {ANNEE}")
    print("=" * LARGEUR)


def afficher_releve(matricule: str, etudiants: Fiches, notes: Notes) -> None:
    """Affiche le relevé de notes de l'étudiant portant ce matricule."""
    fiche = etudiants[matricule]
    notes_etudiant = notes.get(matricule, {})

    print()
    print(f"Étudiant : {fiche['nom']}")
    print(f"Matricule : {matricule}")
    print(f"Filière   : {fiche['filiere']}")
    print("-" * LARGEUR)
    print(f"{'Module':<30}{'Coef.':>6}{'Note':>8} Décision")
    for module, coefficient in COEFFICIENTS.items():
        if module in notes_etudiant:
            note = notes_etudiant[module]

            print(
                f"{module:<30}{coefficient:>6}{note:>8.2f} {determiner_decision(note)}"
            )
        else:
            print(f"{module:<30}{coefficient:>6}{'-':>8} Non noté")
    print("-" * LARGEUR)

    if notes_etudiant:
        moyenne = calculer_moyenne_generale(notes_etudiant)
        print(f"{'Moyenne générale':<36}{moyenne:>8.2f} {determiner_mention(moyenne)}")


def afficher_classement(etudiants: Fiches, notes: Notes) -> None:
    """Affiche le classement général de la promotion."""
    print()
    print(f"{'Rang':<6}{'Nom':<24}{'Moyenne':>8} {'Mention':<12}Décision")
    print("-" * LARGEUR)
    for rang, (matricule, moyenne) in enumerate(classer(notes), start=1):
        nom = etudiants[matricule]["nom"]
        mention = determiner_mention(moyenne)
        print(
            f"{rang:<6}{nom:<24}{moyenne:>8.2f} {mention:<12}{determiner_decision(moyenne)}"
        )


def afficher_filieres(etudiants: Fiches) -> None:
    """Affiche les étudiants de chaque filière."""
    print()
    for filiere, noms in regrouper_par_filiere(etudiants).items():
        print(f"{filiere} ({len(noms)})")
        for nom in noms:
            print(f" {nom}")


def afficher_controle(
    inscriptions: list[Inscription], etudiants: Fiches, notes: Notes
) -> None:
    """Signale les inscriptions en double et celles qui n'ont pas de note."""
    print()
    print(f"Inscriptions saisies    : {len(inscriptions)}")
    print(f"Inscriptions distinctes : {len(set(inscriptions))}")

    print("Inscriptions en double :")
    for matricule, module in sorted(trouver_doublons(inscriptions)):
        print(f" {etudiants[matricule]['nom']} - {module}")

    print("Inscriptions sans note :")
    for matricule, module in sorted(trouver_notes_manquantes(inscriptions, notes)):
        print(f" {etudiants[matricule]['nom']} - {module}")


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    etudiants = creer_etudiants_exemple()
    notes = creer_notes_exemple()
    inscriptions = creer_inscriptions_exemple(etudiants)
    afficher_entete()

    while True:
        print()
        print("1. Relevé de notes d'un étudiant")
        print("2. Classement général")
        print("3. Étudiants par filière")
        print("4. Contrôle des inscriptions")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                matricule = input("Matricule : ").strip().upper()
                if matricule in etudiants:
                    afficher_releve(matricule, etudiants, notes)
                else:
                    print(f"Aucun étudiant ne porte le matricule {matricule}.")
            case "2":
                afficher_classement(etudiants, notes)
            case "3":
                afficher_filieres(etudiants)
            case "4":
                afficher_controle(inscriptions, etudiants, notes)
            case "0":
                print("Fin du programme. Jazakoumoullahou Khayran !")
                break
            case _:
                print("Choix invalide : tapez un chiffre de 0 à 4.")


if __name__ == "__main__":
    main()