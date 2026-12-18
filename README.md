# Mon jeu d'aventure textuel : CHASSE AU TRÉSOR

Un jeu d'aventure textuel en ligne de commande développé en Python.
Le joueur explore différentes scènes, fait des choix avec son clavier et tente de trouver le trésor.

## Objectifs du projet

Ce projet permet d'apprendre les bases de la programmation Python à travers une application ludique :

- Les dictionnaires et les tuples
- Les boucles `while`
- Les conditions `if`, `else` et `not`
- Les fonctions
- La saisie utilisateur avec `input()`
- La gestion d'un projet avec Visual Studio Code

## Prérequis

- Python 3
- Visual Studio Code ou tout autre éditeur de texte
- Un terminal

## Structure actuelle du projet

```text
Mon_jeu_aventure/
├── .gitignore
├── README.md
├── inventaire.py
├── jeu.py
├── joueur.py
├── sauvegarde.json
└── tests/
    └── test_jeu.py
```

- `jeu.py` contient les scènes, les choix, la boucle principale et la gestion de la fin de partie.
- `inventaire.py` et `joueur.py` sont des modules prêts à accueillir les fonctionnalités prévues.
- `sauvegarde.json` est le fichier réservé aux futures sauvegardes.
- `tests/test_jeu.py` contient les tests du jeu.
- `.gitignore` exclut les fichiers temporaires et les environnements locaux Python.
- `README.md` présente le projet et les instructions d'utilisation.

## Installation et lancement

1. Téléchargez ou clonez le projet.
2. Ouvrez le dossier `Mon_jeu_aventure` dans VS Code.
3. Ouvrez un terminal intégré.
4. Placez-vous dans le dossier du projet.
5. Lancez le jeu :

```bash
python3 jeu.py
```

Sous Windows, la commande suivante peut également être utilisée :

```bash
python jeu.py
```

Pour lancer les tests :

```bash
python3 -m unittest discover -s tests
```

## Comment jouer

Le jeu se déroule entièrement dans le terminal :

1. Une description de la scène s'affiche.
2. Les options disponibles sont numérotées.
3. Tapez le numéro d'une option puis appuyez sur `Entrée`.
4. À la fin de la partie, tapez `o` pour rejouer ou `n` pour quitter.
5. Si vous saisissez un choix invalide, le jeu vous demande de recommencer.

## Scènes disponibles

- **Entrée** : point de départ avec une porte en bois et un escalier
- **Couloir** : mène vers le trésor, la cellule ou l'entrée
- **Grenier** : contient des caisses menant au trésor
- **Cellule** : piège le joueur, mais une trappe permet de sortir
- **Trésor** : scène finale correspondant à la victoire

## Fonctionnalités actuelles

- Navigation entre les scènes à l'aide d'un dictionnaire
- Affichage des descriptions et des options
- Boucle principale du jeu
- Gestion des choix invalides
- Possibilité de quitter la cellule
- Proposition de rejouer à la fin de l'aventure

## Évolutions prévues

### Version 2.0

- Ajouter un inventaire avec un sac à dos
- Permettre de récupérer des objets comme une clé, une torche ou une épée
- Ajouter des points de vie
- Ajouter des dangers et la possibilité de perdre
- Ajouter un système de score avec des pièces d'or
- Ajouter de nouvelles scènes
- Sauvegarder la progression dans un fichier JSON

### Version 3.0

- Transformer les scènes en classes avec la programmation orientée objet
- Ajouter une interface graphique avec Tkinter
- Créer une interface web avec Flask
- Enregistrer les scores dans une base de données SQLite

## Auteur

- Carole Josepha