# Documentation du projet NSI

## 1. Présentation du projet

Le but du jeu est de contrôler un personnage (P) qui doit avancer dans plusieurs niveaux en évitant les ennemis et les obstacles. Pour terminer un niveau, il faut réussir à atteindre la sortie (E).

Il y a différents types d'ennemis et d'éléments comme les projectiles et les portails. Nous avons aussi ajouté un système de sauvegarde pour pouvoir reprendre une partie plus tard.

## 2. Comment le jeu fonctionne

### Organisation du code

Nous avons séparé le programme en plusieurs fichiers Python pour que le code soit plus facile à comprendre et à modifier.

- `game.py` : gère le fonctionnement principal du jeu, les déplacements, les ennemis...
- `levels.py` : contient les niveaux du jeu.
- `menus.py` : s'occupe des menus.

### Les niveaux

Nous avons choisi de représenter les niveaux sous forme de grilles en deux dimensions, avec des listes.

Chaque case représente un élément du jeu : un mur, un espace vide, un ennemi, le joueur ou une sortie.

Pour connaître la position d'un élément, nous utilisons deux coordonnées `(x, y)` : une pour la colonne (y) et une pour la ligne (x).

### Les déplacements et les collisions

Quand le joueur veut se déplacer, le programme vérifie la case vers laquelle il souhaite aller.

Selon ce qu'il y a sur cette case :
- Il peut avancer si elle est libre.
- Il peut être bloqué par un mur.
- Il peut rencontrer un ennemi et recomencer le niveau par conséquent.
- Il peut utiliser un portail.
- Il peut terminer le niveau en atteignant la sortie.

### Les ennemis

Nous avons créé plusieurs types d'ennemis.

Certains se déplacent de manière aléatoire (G), alors que d'autres suivent le joueur (D). Il y a egalement des tourelles qui peuvent tirer des projectiles (T et t).

### L'affichage et les sauvegardes

Pour afficher le jeu dans le terminal, nous avons utilisé la bibliothèque Python `curses`. Elle permet de gérer les déplacements du joueur au clavier et de mettre à jour l'affichage pendant la partie.

Les sauvegardes sont enregistrées dans des fichiers csv. Afin conserver la progression du joueur et de reprendre une partie plus tard.

## 3. Nos choix techniques

Voici quelques choix que nous avons faits pendant le développement :

| Outil ou méthode | Pourquoi nous l'avons utilisé |
|---|---|
| Listes | Pour représenter les niveaux sous forme de grilles. |
| Fonctions | Pour séparer les différentes parties du programme. |
| Tuples | Pour stocker les positions avec deux coordonnées. |
| `random` | Pour ajouter de l'aléatoire dans certains déplacements des ennemis. |
| `curses` | Pour afficher le jeu et gérer les touches du clavier dans le terminal. |
| CSV | Pour enregistrer les sauvegardes. |
| `deepcopy` | Pour copier un niveau sans modifier le niveau original. |

## 4. Notre organisation en groupe

Nous avons utilisé Git et GitHub.

Cela nous a permis de mettre le projet au même endroit, de partager facilement nos modifications et de retrouver les anciennes versions du code.

Nous avons utilisé plusieurs branches Git pour pouvoir travailler sur différentes modifications sans changer directement la version principale du jeu.

## 5. Pourquoi avons-nous utilisé GitHub ?

Nous avons choisi GitHub car il propose plusieurs outils utiles pour travailler à plusieurs sur un même projet.

### Les branches

Nous avons utilisé des branches pour travailler sur différentes modifications sans toucher directement à la branche principale appelée `main`.

Cela permet à chacun de travailler de son côté.

### Les Pull Requests

Quand une modification est terminée, nous pouvons créer une Pull Request pour proposer de l'ajouter à la branche principale.

Cela permet de vérifier les changements avant de les intégrer au projet.


## 6. Bilan

Ce projet nous a permis de mettre en pratique plusieurs notions vues en NSI, comme les listes, les fonctions, les boucles...

Nous avons aussi appris à travailler à plusieurs avec Git et GitHub.

Le développement du jeu nous a permis de rencontrer différents problèmes, notamment pour gérer les déplacements, les collisions et les comportements des ennemis, et de trouver des solutions pour les résoudre.
