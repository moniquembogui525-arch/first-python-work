txt = str(input("entrer un texte: "))
x = txt.count("a")
y =txt.count("e")
z =txt.count("i")
n =txt.count("o")
t =txt.count("u")
s =txt.count("y")

voy = x + y + z + n + t + s
tail = len(txt)
con = tail - voy
wor = len(txt.split())
T = txt.isupper()
L= txt.islower

def count_voy():
   
    if voy == 0:
        print("ce texte ne contient pas de voyelles")
    else:
        print("ce texte contient, ", voy)


def count_con():
    if con <= 0:
        print("ce texte ne contient pas de consonne")
    else:
        print("le nombre de consonne s'eleve a: ", con)

def count_car():
    if tail == 0:
        print("ce texte ne contient pas de caracteres")
    else:
        print("le nombre de caractere s'eleve a: ", tail)

def count_wor():
    if wor == 0:
        print("Ce texte ne contient pas de mots")
    else:
        print(f"Ce texte contient {wor} mots.")

def maj():
    if wor == 0:
        print("Ce texte ne contient pas de mots")
    else:
        if T == True:
            print("ce texte est deja en majuscule")
        else:
            print("le texte en majuscule est: ", txt.upper())


def low():
    if wor == 0:
        print("entrer d'abord un texte")
    else:
        if L == True:
            print("ce texte est deja en minuscule")
        else:
            print("le texte en minuscule est: ", txt.lower())

def menu():
    print("------ MENU PRINCIPALE-------")

    for option in options:
        print(option)
    
  


options= ["1. COMPTER LE NOMBRE DE VOYELLE",
          "2. COMPTER LE NOMBRE DE consonne",
           "3. COMPTER LE NOMBRE DE CARACTERES",
           "4. COMPTER LE NOMBRE DE MOTS",
           "5. METTRE LE TEXTE EN MAJUSCULE",
           "6. METTRE LE TEXTE EN MINUSCULE",
           "0. QUITTER"]

while True:
    
    menu()
    choix = input("entrer votre choix: ")
    match choix:
        case "1":
            count_voy()

        case "2":
            count_con()
        case "3":
            count_car()
        case "4":
            count_wor()
        case "5":
            maj()
        case "6":
            low()
        case "0":
            exit()
        case _:
            print("valeur invalide bien vouloir entrer une valeur parmi les options ci-dessus")
            choix = input("entrer votre choix: ")

    
    




      
       
    



    
