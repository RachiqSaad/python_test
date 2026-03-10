def saluer(nom):
    print("Bonjour, " + nom + "!,  cest un plaisir de vous rencontrer.")



if __name__ == "__main__":
    nom_utilisateur = input("Entrez votre nom: ")
    saluer(nom_utilisateur)