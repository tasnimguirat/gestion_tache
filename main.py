
taches = []

while True:
    print("\n===== GESTION DES TACHES =====")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer une tache comme terminee")
    print("0. Quitter")
    choix = input("Votre choix : ")

    if choix == "1":
        titre = input("Titre de la tache : ")

        if titre.strip() == "":
            print("Erreur : le titre ne peut pas etre vide.")
        else:
            tache = {
                "titre": titre.strip(),
                "etat": "A faire"
            }
            taches.append(tache)
            print("Tache ajoutee avec succes.")

    elif choix == "2":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            print("\nListe des taches :")

            for i, tache in enumerate(taches, 1):
                print(f"{i}. {tache['titre']} [{tache['etat']}]")

    elif choix == "3":
        recherche = input("Entrer un mot-cle : ")
        trouve = False

        for tache in taches:
            if recherche.lower() in tache["titre"].lower():
                print("Tache trouvee :", tache["titre"])
                print("Etat :", tache["etat"])
                trouve = True

        if not trouve:
            print("Aucune tache trouvee.")

    # Modifier une tache
    elif choix == "4":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            for i, tache in enumerate(taches, 1):
                print(f"{i}. {tache['titre']}")

            numero = int(input("Numero de la tache a modifier : "))

            if numero >= 1 and numero <= len(taches):
                nouveau_titre = input("Nouveau titre : ")

                if nouveau_titre.strip() == "":
                    print("Erreur : le titre ne peut pas etre vide.")
                else:
                    taches[numero - 1]["titre"] = nouveau_titre.strip()
                    print("Tache modifiee avec succes.")
            else:
                print("Erreur : numero de tache inexistant.")
    elif choix == "5":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            for i, tache in enumerate(taches, 1):
                print(f"{i}. {tache['titre']}")

            numero = int(input("Numero de la tache a supprimer : "))

            if numero >= 1 and numero <= len(taches):
                confirmation = input("Confirmer la suppression ? (oui/non) ")

                if confirmation.lower() == "oui":
                    taches.pop(numero - 1)
                    print("Tache supprimee avec succes.")
                else:
                    print("Suppression annulee.")
            else:
                print("Erreur : numero de tache inexistant.")

    elif choix == "6":
        if len(taches) == 0:
            print("La liste des taches est vide.")
        else:
            for i, tache in enumerate(taches, 1):
                print(f"{i}. {tache['titre']} [{tache['etat']}]")

            numero = int(input("Numero de la tache terminee : "))

            if numero >= 1 and numero <= len(taches):
                taches[numero - 1]["etat"] = "Terminee"
                print("Tache marquee comme terminee.")
            else:
                print("Erreur : numero de tache inexistant.")
    elif choix == "0":
        print("Fermeture du programme.")
        break

    else:
        print("Erreur : choix invalide.")

