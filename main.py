
taches = []

while True:
    print("\n===== GESTION DES TACHES =====")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre de la tache : ")

        if titre.strip() == "":
            print("Erreur : le titre ne peut pas etre vide.")
        else:
            taches.append(titre.strip())
            print("Tache ajoutee avec succes.")

    elif choix == "2":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            print("Liste des taches :")
            for i, tache in enumerate(taches, 1):
                print(f"{i}. {tache}")

    elif choix == "3":
        recherche = input("Entrer un mot-cle : ")
        trouve = False

        for tache in taches:
            if recherche.lower() in tache.lower():
                print(f"Tache trouvee : {tache}")
                trouve = True

        if not trouve:
            print("Aucune tache trouvee.")

    elif choix == "4":
        if len(taches) == 0:
            print("Aucune tache a modifier.")
        else:
            for i, tache in enumerate(taches, 1):
                print(f"{i}. {tache}")

            try:
                numero = int(input("Numero de la tache a modifier : "))

                if 1 <= numero <= len(taches):
                    nouveau_titre = input("Nouveau titre : ")

                    if nouveau_titre.strip() != "":
                        taches[numero - 1] = nouveau_titre.strip()
                        print("Tache modifiee avec succes.")
                    else:
                        print("Erreur : le titre ne peut pas etre vide.")
                else:
                    print("Numero invalide.")

            except ValueError:
                print("Erreur : entrez un numero valide.")

    elif choix == "5":
        if len(taches) == 0:
            print("Aucune tache a supprimer.")
        else:
            for i, tache in enumerate(taches, 1):
                print(f"{i}. {tache}")

            try:
                numero = int(input("Numero de la tache a supprimer : "))

                if 1 <= numero <= len(taches):
                    del taches[numero - 1]
                    print("Tache supprimee avec succes.")
                else:
                    print("Numero invalide.")

            except ValueError:
                print("Erreur : entrez un numero valide.")

    elif choix == "0":
        print("Fermeture du programme.")
        break

    else:
        print("Erreur : choix invalide.")