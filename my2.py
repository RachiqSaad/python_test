def saluer_matin(heure):
    if 5 <= heure < 12:
        print("Bonjour! C'est une belle matinée.")
    elif 12 <= heure < 18:
        print("Bon après-midi! Profitez de votre journée.")
    elif 18 <= heure < 22:
        print("Bonsoir! Passez une agréable soirée.")
    else:
        print("Bonne nuit! Reposez-vous bien.")



if __name__ == "__main__":
    heure_actuelle = int(input("Entrez l'heure actuelle (0-23): "))
    saluer_matin(heure_actuelle)