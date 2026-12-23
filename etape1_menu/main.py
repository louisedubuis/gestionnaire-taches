from fonctions import afficher_menu


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix inconnu.")


if __name__ == "__main__":
    main()
