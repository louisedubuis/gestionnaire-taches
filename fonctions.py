def afficher_menu():
    print("\n=== Gestionnaire de tâches ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("0. Quitter")


def ajouter(taches):
    titre = input("Nom de la tâche : ").strip()
    if titre == "":
        print("Le nom ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée.")


def afficher(taches):
    if not taches:
        print("Aucune tâche.")
        return
    for numero, tache in enumerate(taches, start=1):
        etat = "x" if tache["terminee"] else " "
        print(f"{numero}. [{etat}] {tache['titre']}")
