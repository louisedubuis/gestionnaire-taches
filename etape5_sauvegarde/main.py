from fonctions import afficher_menu, ajouter, afficher, terminer, supprimer, charger, sauvegarder


def main():
    taches = charger()
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "0":
            print("Au revoir !")
            break
        elif choix == "1":
            ajouter(taches)
            sauvegarder(taches)
        elif choix == "2":
            afficher(taches)
        elif choix == "3":
            terminer(taches)
            sauvegarder(taches)
        elif choix == "4":
            supprimer(taches)
            sauvegarder(taches)
        else:
            print("Choix inconnu.")


if __name__ == "__main__":
    main()
