# TP 2 : Ticket de caisse

## Question 1

Saisie : 850,5 pour le prix unitaire

Dernière ligne du message : ValueError: invalid literal for int() with base 10: '850,5'

Ligne : 8

Explication : la fonction int ne convertit que des chaînes composées de
chiffres. La virgule n'est pas acceptée, donc la conversion échoue et le
programme s'arrête.
## Question 2

Modification : retrait de int(...) autour de la saisie de la quantité (saisie : 6)

Le programme s'arrête à la ligne 14, avec l'erreur : TypeError: can't multiply sequence by non-int of type 'float'
## Question 3

Pourquoi pas plus tôt : sans int, la quantité est la chaîne "6". À la ligne 12,
prix_unitaire * quantite multiplie un entier par une chaîne, ce que Python
autorise : la chaîne est répétée 850 fois, sans aucune erreur. L'erreur
n'apparaît qu'à la ligne 14, où cette chaîne est multipliée par un réel
(TAUX_REMISE), opération impossible.