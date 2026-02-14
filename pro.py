options = [
    "1. Creer une personne",
    "2. Modifier une personne",
    "3. Supprimer une personne ",
    "4. Rechercher une personne",
    "5. Afficher tout le monde",
    "6. Quitter"
]

while True:
    print( "-- Menu principale--")
    for option in options:
        print("entrer votre choix : ")
        
    choix = input("entrer votre choix: ")

    if choix == "1":
            name = input('entrer votre nom: '),
            prenom= input('entrer votre prenom: '),
            age= int(input('entrer votre age ')),
            user = {
            "nom": name,
            "pnom": prenom,
            "ag": age

            }
            print(user)
        
        
    else :
        print("ok")

    # elif choix == "3":
    # elif choix == "4":
    # elif choix == "5":
    # elif choix == "6":
       
    








