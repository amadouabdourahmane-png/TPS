# Réponses aux questionnaires du tp
 # Question 2 : 
 Résultat de uv --version :
  uv 0.13.9 (x86_64-unknown-linux-gnu)
 Résultat de uv python install 3.14 :

Installed Python 3.14.10 in 1m 23s
 cpython-3.14.10-linux-x86_64-gnu (python3.14)
Résultat de uv python list --only-installed :

cpython-3.14.10-linux-x86_64-gnu    /usr/bin/python3.14
cpython-3.14.10-linux-x86_64-gnu    /usr/bin/python3 -> python3.14
cpython-3.14.10-linux-x86_64-gnu    /usr/bin/python -> python3
cpython-3.14.10-linux-x86_64-gnu    .local/bin/python3.14 -> .local/share/uv/python/cpython-3.14.10-linux-x86_64-gnu/bin/python3.14
cpython-3.14.10-linux-x86_64-gnu    .local/share/uv/python/cpython-3.14.10-linux-x86_64-gnu/bin/python3.14
cpython-3.13.15-linux-x86_64-gnu    /usr/bin/python3.13
# Question 4

La valeur de 2 puissance 64 aurait pas tenu dans un unsigned long de 64 bits en C.Un unsigned long de 64 bits permet de représenter les valeurs de 0 à 2 puissance 64 moins 1, soit 18446744073709551615. La valeur 2 puissance 64
vaut 18446744073709551616, c'est-à-dire une unité de plus que le maximum : il y
aurait débordement. En Python, les entiers n'ont pas de taille maximalem donc non.

# calculs dans le mode interactif

365 * 24 * 60 * 60 : 31536000

2027 // 12 : 168

2027 % 12 : 11

2 ** 64 : 18446744073709551616
# Pour lq partie C 
# Question 1
Type d'erreur : SyntaxError
print("As-Salamou Aleykoum !) : SyntaxError: unterminated string literal (detected at line 1)
# Question 2

SyntaxError : SyntaxError: '(' was never closed, ligne 8
IndentationError : IndentationError: expected an indented block after 'if' statement on line 10, ligne 11
NameError : NameError: name 'Moyenne' is not defined. Did you mean: 'moyenne'?, ligne 9

 # Les questions 5 et 10 ne sont pas la