import random  # Permet de tirer des éléments au hasard
import time    # Permet de faire une pause dans le programme

# Liste des 4 mouvements possibles : Gauche, Haut, Bas, Droite
MOUVEMENTS = ["G", "H", "B", "D"]


def creer_choregraphie(longueur):
    choregraphie = []  # On part d'une liste vide
    for _ in range(longueur):  # On répète "longueur" fois
        mouvement = random.choice(MOUVEMENTS)  # On choisit un mouvement au hasard
        choregraphie.append(mouvement)         # On l'ajoute à la liste
    return choregraphie


def afficher_choregraphie(choregraphie, duree):
    # "".join() colle les lettres de la liste en un seul mot (ex: "GHHD")
    print("Regardez bien:", "".join(choregraphie))
    time.sleep(duree)  # Attend "duree" secondes
    print("\n" * 40)   # Affiche 40 lignes vides pour effacer l'écran


def lire_reponse():
    texte = input("Votre chorégraphie: ")
    # Met en majuscules, retire les espaces, puis découpe en liste de lettres
    texte_propre = texte.upper().replace(" ", "")
    return list(texte_propre)


def verifier(choregraphie, reponse):
    # Renvoie True si les deux listes sont identiques, False sinon
    return choregraphie == reponse


def jouer_partie():
    niveau = 3  # On commence avec 3 mouvements
    score = 0   # Score de départ

    while True:
        choregraphie = creer_choregraphie(niveau)
        afficher_choregraphie(choregraphie, 2)
        reponse = lire_reponse()

        if verifier(choregraphie, reponse):
            print("Bravo !")
            score += 1
            niveau += 1  # La prochaine chorégraphie aura 1 mouvement de plus
        else:
            print("Raté ! C'était :", "".join(choregraphie))
            break  # Arrête la boucle en cas d'erreur

    return score


# Lancement du jeu
score = jouer_partie()
print("Votre score:", score)