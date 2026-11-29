# Partie E : Suivi du stock

## Question 1


Un tuple ne peut pas être modifié. Dans vendre, je déballe le tuple de
l'article (nom_article, prix, en_stock = stock[position]), puis je construis
un nouveau tuple avec la quantité diminuée et je le range à la même position
de la liste : stock[position] = (nom_article, prix, en_stock - quantite).

J'ai utilisé sorted dans trier_par_valeur. Avec sort, la liste reçue aurait
été triée sur place : l'ordre du stock aurait été modifié définitivement, et
la fonction aurait renvoyé None (liste.sort() ne renvoie rien), au lieu de la
liste triée attendue.

## Question 2

Oui, vendre modifie la liste reçue : elle remplace le tuple de l'article par
un nouveau tuple à la quantité diminuée. Sa docstring l'indique : « Modifie la
liste reçue : le tuple de l'article est remplacé par un nouveau tuple dont la
quantité est diminuée. »