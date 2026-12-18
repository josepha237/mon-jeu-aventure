# Projet1 : Jeu d'aventure textuel
#Version 1 : Structure de base avec un dictionnaire de scènes

# Comment ça se passe ?
# Chaque scène est un dictionnaire affiché avec : 
# "description" : le texte est affiché au joueur 
# "options" : un dictionnaire (choix : scène suivante)

scenes = {
    "entree":{
        "description": (
            "Vous vous reveillez dans une pièce sombre et humide.\n"
            "Une porte en bois est devant vous. A votre droite, un escalier monte.\n"
            'Que faites-vous ?'
        ),
        "options":{
            "1":("Ouvrir la porte","couloir"),
            "2":("Monter l'escalier","grenier"),
            "3":("Rester assis", "entree")
        },
    },
    "couloir":{
        "description":(
            "Vous etes dans un long couloir éclairé par des torches.\n"
            "Au bout une lueur étrange. Une porte à gauche semble verrouillée.\n"
            "Que faites-vous ?"
        ),
        "options":{
            "1":("Avancer vers la lueur", "tresor"),
            "2":("Essayer une porte de gauche", "cellule"),
            "3":("Revenir en arrière","entree")
        },
    },
    "grenier":{
        "description" :(
            "Le grenier est poussiéreux. Des caisses sont empilées.\n"
            "Vous entendez un bruit derrière vous....\n"
            "Que faites-vous ?"
        ),
        "options":{
            "1":("Ouvrir une caisse", "tresor"),
            "2":("Descendre rapidement", "couloir")
        },

    },
    "cellule":{
        "description" :(
            "La porte s'est refermée derrière vous. Vous etes enfermé.\n"
            "Un trou dans le mur laisse passer un filet de lumière.\n"
            "Mais vous remarquez une petite trappe au sol menant vers l'escalier"
            "Que faites-vous ?"
        ),
        "options":{
            "1":("Regarder par le trou","tresor"),
            "2":("Crier à l'aide", 'entree'),
            "3":("Ramper par la trappe vers l'escalier","grenier")
        },

    },
    "tresor":{
        "description" :(
            "Vous découvrez un coffre rempli de pièce d'or, de perles et de diamants !\n"
            "Des montagnes de richesses s'étendent devant vous. Vous etes riches pour le reste de vos jours"
            " Félicitation, vous avez gagné !!!!!!!!!!"
        ),
        "options":{}, #scène finale 
    }
}

def jouer():
    """Boucle principale du jeu d'aventure"""
    scene_actuelle = "entree" #Le jeu commence à l'entée

    while True:
        #Récupération de la scène actuelle
        scene = scenes[scene_actuelle]

        #aAffichage de la description
        print("\n"+ "="*50)
        print(scene["description"])
        print("="*50)

        #Vérifions si c'est une scène finale (plus d'options)
        if not scene["options"]:
            print("\nFin de l'aventure. Merci d'avoir joué!")
            rejouer = input("Voulez-vous rejouer? (o/n):").strip().lower()
            if rejouer == "o":
                scene_actuelle = "entree" #On retourne au tout début
                continue
            else:
                print("A bientot!")
                break

        #Affichons les options
        print("\n Options:")
        for choix,(texte,_) in scene["options"].items():
            print(f"{choix}. {texte}")

        #choix du joueur
        choix_joueur = input("\n Votre choix:").strip()

        #Validons le choix du joueur
        if choix_joueur not in scene["options"]:
            print("Choix invalide. Reéssayer.")
            continue

         #Passer à la scène suivante
        _,scene_actuelle = scene["options"][choix_joueur]

# le main() du programme
if __name__=="__main__":
    print("Bienvenue dans l'aventure du siècle!!!!")
    jouer()