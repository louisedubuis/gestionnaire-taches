from fonctions import afficher_menu, ajouter, afficher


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
        else:
            print("Choix inconnu.")


if __name__ == "__main__":
    main()
