# ============================================================
# PROJET 1 : JEU D'AVENTURE TEXTUEL - Version 2.1
# Ajout : inventaire, PV, score, scènes cohérentes, clé requise
# ============================================================

# --- Données du joueur ---
joueur = {
    "pv": 10,
    "or": 0,
    "inventaire": [],
}

# --- Les scènes du jeu ---
scenes = {
    "entree": {
        "description": (
            "Vous vous réveillez dans une pièce sombre et humide.\n"
            "Une porte en bois est devant vous. À votre droite, un escalier monte.\n"
            "Que faites-vous ?"
        ),
        "options": {
            "1": ("Ouvrir la porte", "couloir"),
            "2": ("Monter l'escalier", "grenier"),
            "3": ("Fouiller la pièce", "entree"),
        },
        "objet": None,
        "degats": 0,
    },
    "couloir": {
        "description": (
            "Vous êtes dans un long couloir éclairé par des torches.\n"
            "Au bout, une lueur étrange. Une porte à gauche semble verrouillée.\n"
            "Que faites-vous ?"
        ),
        "options": {
            "1": ("Avancer vers la lueur", "porte_tresor"),
            "2": ("Essayer la porte de gauche", "cellule"),
            "3": ("Revenir en arrière", "entree"),
        },
        "objet": "🔑 Clé rouillée",
        "degats": 0,
    },
    "grenier": {
        "description": (
            "Le grenier est poussiéreux. Des caisses sont empilées.\n"
            "Vous entendez un bruit derrière vous...\n"
            "Que faites-vous ?"
        ),
        "options": {
            "1": ("Ouvrir une caisse", "tresor"),
            "2": ("Descendre rapidement", "couloir"),
        },
        "objet": "🗡️ Épée rouillée",
        "degats": 1,
    },
    "cellule": {
        "description": (
            "La porte s'est refermée derrière vous. Vous êtes enfermé.\n"
            "Un trou dans le mur laisse passer un filet de lumière.\n"
            "Vous remarquez une petite trappe au sol.\n"
            "Que faites-vous ?"
        ),
        "options": {
            "1": ("Regarder par le trou", "cellule_trou"),
            "2": ("Crier à l'aide", "entree"),
            "3": ("Ramper par la trappe vers l'escalier", "grenier"),
        },
        "objet": None,
        "degats": 2,
    },
    "cellule_trou": {
        "description": (
            "Vous collez votre œil au trou. Vous apercevez une salle scintillante\n"
            "remplie d'or... mais le trou est trop petit pour passer.\n"
            "Il vous faut trouver un autre chemin."
        ),
        "options": {
            "1": ("Reculer dans la cellule", "cellule"),
        },
        "objet": None,
        "degats": 0,
    },
    "porte_tresor": {
        "description": (
            "Vous arrivez devant une lourde porte verrouillée.\n"
            "Une serrure rouillée attend une clé..."
        ),
        "options": {
            "1": ("Utiliser la clé", "tresor"),
            "2": ("Rebrousser chemin", "couloir"),
        },
        "objet": None,
        "degats": 0,
        "requis": "🔑 Clé rouillée",  # objet nécessaire pour l'option 1
    },
    "tresor": {
        "description": (
            "🎉 Vous découvrez un coffre débordant de pièces d'or, de rubis et de diamants !\n"
            "Des montagnes de richesses s'étendent devant vous.\n"
            "Félicitations, vous avez gagné !"
        ),
        "options": {},
        "objet": None,
        "degats": 0,
        "butin": 5000,
    },
}


def afficher_statut():
    """Affiche l'état actuel du joueur."""
    objets = ", ".join(joueur["inventaire"]) if joueur["inventaire"] else "aucun"
    print(f"\n❤️ PV : {joueur['pv']} | 💰 Or : {joueur['or']} | 🎒 Inventaire : {objets}")


def jouer():
    """Boucle principale du jeu d'aventure."""
    scene_actuelle = "entree"

    while True:
        scene = scenes[scene_actuelle]

        print("\n" + "=" * 50)
        print(scene["description"])
        print("=" * 50)

        # Gestion de l'objet présent dans la scène
        if scene.get("objet") and scene["objet"] not in joueur["inventaire"]:
            prendre = input(f"Un objet est ici : {scene['objet']}. Le prendre ? (o/n) : ").strip().lower()
            if prendre == "o":
                joueur["inventaire"].append(scene["objet"])
                print(f"✅ Vous avez ajouté {scene['objet']} à votre inventaire.")

        # Gestion des dégâts
        if scene.get("degats", 0) > 0:
            joueur["pv"] -= scene["degats"]
            print(f"💥 Vous subissez {scene['degats']} dégât(s) ! PV restants : {joueur['pv']}")
            if joueur["pv"] <= 0:
                print("\n💀 Vous êtes mort... Fin de l'aventure.")
                break

        # Gestion du butin
        if scene.get("butin") and joueur["or"] == 0:
            joueur["or"] += scene["butin"]
            print(f"\n💰 Vous récoltez {scene['butin']} pièces d'or !")

        afficher_statut()

        # Vérifions si c'est une scène finale
        if not scene["options"]:
            print("\n🏁 Fin de l'aventure. Merci d'avoir joué !")
            rejouer = input("Voulez-vous rejouer ? (o/n) : ").strip().lower()
            if rejouer == "o":
                joueur["pv"] = 10
                joueur["or"] = 0
                joueur["inventaire"] = []
                scene_actuelle = "entree"
                continue
            else:
                print("À bientôt !")
                break

        # Affichons les options
        print("\nOptions:")
        for choix, (texte, _) in scene["options"].items():
            print(f"  {choix}. {texte}")

        # Choix du joueur
        choix_joueur = input("\nVotre choix : ").strip()

        # Validons le choix du joueur
        if choix_joueur not in scene["options"]:
            print("❌ Choix invalide. Réessayez.")
            continue

        # Vérification de l'objet requis pour la scène
        if scene.get("requis") and scene["requis"] not in joueur["inventaire"]:
            print(f"🔒 Il vous faut : {scene['requis']} pour continuer.")
            continue

        # Passer à la scène suivante
        _, scene_actuelle = scene["options"][choix_joueur]


if __name__ == "__main__":
    print("🗺️  Bienvenue dans l'aventure du siècle !!!!")
    jouer()