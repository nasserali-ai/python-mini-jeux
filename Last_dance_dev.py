import random  # Importe le module random pour générer un nombre au hasard


def jouer():
    # L'ordinateur choisit un nombre secret entre 1 et 100 inclus
    secret = random.randint(1, 100)
    essais_max = 7   # Nombre d'essais autorisés avant de perdre
    essais = 0       # Compteur d'essais utilisés

    print("J'ai choisi un nombre entre 1 et 100.")
    print(f"Tu as {essais_max} essais pour le trouver !")

    # Tant qu'il reste des essais disponibles
    while essais < essais_max:
        saisie = input(f"\nEssai {essais + 1}/{essais_max} — Ta proposition : ")

        # Vérifie que la saisie contient uniquement des chiffres (refuse les lettres, espaces, etc.)
        if not saisie.isdigit():
            print("Merci d'entrer un nombre entier valide (pas de texte).")
            continue  # Revient au début de la boucle sans compter cet essai

        # Convertit le texte tapé par l'utilisateur en nombre entier
        proposition = int(saisie)
        essais += 1  # On compte cet essai valide

        # Comparaison avec le nombre secret
        if proposition < secret:
            print("Plus grand !")
        elif proposition > secret:
            print("Plus petit !")
        else:
            print(f"Gagné ! Le nombre était bien {secret}. Trouvé en {essais} essai(s).")
            return  # Termine la fonction jouer() car le joueur a gagné

    # Si on sort de la boucle while, c'est que les 7 essais sont épuisés
    print(f"\nPerdu ! Tu as dépassé les {essais_max} essais. Le nombre était {secret}.")


# Boucle principale pour permettre de rejouer
while True:
    jouer()
    rejouer = input("\nVeux-tu rejouer ? (o/n) : ").lower()
    if rejouer != "o":
        print("À bientôt !")
        break  # Sort de la boucle principale et arrête le programme