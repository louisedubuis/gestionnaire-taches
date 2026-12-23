from fonctions import afficher_menu, ajouter, afficher, terminer, supprimer


def main():
    taches = []
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "0":
            print("Au revoir !")
            break
        elif choix == "1":
            ajouter(taches)
        elif choix == "2":
            afficher(taches)
        elif choix == "3":
            terminer(taches)
        elif choix == "4":
            supprimer(taches)
        else:
            print("Choix inconnu.")


if __name__ == "__main__":
    main()
