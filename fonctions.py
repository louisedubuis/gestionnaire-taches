import json
import os

FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "taches.json")


def charger():
    """Lit les tâches enregistrées (liste vide au premier lancement)."""
    if not os.path.exists(FICHIER):
        return []
    with open(FICHIER, encoding="utf-8") as f:
        return json.load(f)


def sauvegarder(taches):
    """Enregistre les tâches dans le fichier JSON."""
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)


def afficher_menu():
    print("\n=== Gestionnaire de tâches ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Terminer une tâche")
    print("4. Supprimer une tâche")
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


def choisir(taches):
    """Demande un numéro de tâche et renvoie son indice, ou None."""
    afficher(taches)
    if not taches:
        return None
    saisie = input("Numéro de la tâche : ").strip()
    if saisie.isdecimal() and 1 <= int(saisie) <= len(taches):
        return int(saisie) - 1
    print("Numéro invalide.")
    return None


def terminer(taches):
    indice = choisir(taches)
    if indice is not None:
        taches[indice]["terminee"] = True
        print("Tâche terminée.")


def supprimer(taches):
    indice = choisir(taches)
    if indice is not None:
        del taches[indice]
        print("Tâche supprimée.")
