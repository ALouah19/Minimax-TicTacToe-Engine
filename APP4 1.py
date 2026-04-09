from random import choice
import time

couleur_joueur = "blanc"
couleur_ordi = "noir"

grille = [["vide", "vide", "vide"],
          ["vide", "vide", "vide"],
          ["vide", "vide", "vide"]]

# --- AFFICHAGE ---

def afficher_grille(grille):
    lettre = 65
    print("\n      1      2      3") 
    print("  ___________________")
    for ligne in grille:
        print("  |     |     |     |")
        print(chr(lettre) + " |", end="")
        lettre += 1
        for case in ligne:
            if case == "noir": print("  x  |", end="")
            elif case == "blanc": print("  O  |", end="")
            else: print("     |", end="")
        print("\n  |_____|_____|_____|")

# --- LOGIQUE DE SAISIE ---

def est_dans_grille(ligne, colonne):
    if len(ligne) == 1 and len(colonne) == 1:
        return 64 < ord(ligne) < 68 and 48 < ord(colonne) < 52
    return False

def saisie():
    print("Votre case (ex: A1) :")
    case = input().upper()
    if len(case) == 2:
        ligne, colonne = case[0], case[1]
        if est_dans_grille(ligne, colonne):
            return ligne, colonne
    erreur_saisie()
    return saisie()

def transfo(ligne, colonne):
    ligne_idx = ord(ligne) - 65
    colonne_idx = int(colonne) - 1
    return ligne_idx, colonne_idx

def ajouter_pion(ligne, colonne, joueur_courant):
    l, c = transfo(ligne, colonne)
    if grille[l][c] == "vide":
        grille[l][c] = joueur_courant
        return True
    else:
        erreur_emplacement()
        return False

# --- GESTION DES ERREURS ---

def erreur_emplacement():
    print(choice(["Cette case est déjà prise !", "Occupé !", "Choisissez un autre endroit."]))

def erreur_saisie():
    print(choice(["Format invalide (ex: A1)", "Case inexistante !", "Ré-essayez."]))

# --- VERIFICATION DE FIN ---

def end(grille):
    for i in range(3):
        if grille[i][0] == grille[i][1] == grille[i][2] and grille[i][0] != "vide":
            return grille[i][0]
        if grille[0][i] == grille[1][i] == grille[2][i] and grille[0][i] != "vide":
            return grille[0][i]
    if (grille[0][0] == grille[1][1] == grille[2][2] or grille[2][0] == grille[1][1] == grille[0][2]) and grille[1][1] != "vide":
        return grille[1][1]
    for ligne in grille:
        for case in ligne:
            if case == "vide": return "non"
    return "egalite"

def fin_de_partie(grille):
    winner = end(grille)
    if winner in ["noir", "blanc", "egalite"]:
        return winner
    return "non"

# --- INTELLIGENCE ARTIFICIELLE (Algorithme MinMax) ---

def minimax(grille, profondeur, Est_Max, limite_recherche):
    statut = fin_de_partie(grille)
    if statut == couleur_ordi: return 100 - profondeur, []
    if statut == couleur_joueur: return profondeur - 100, []
    if statut == "egalite": return 0, []

    if profondeur >= limite_recherche: return 0, []

    meilleur_chemin = []
    if Est_Max:
        meilleur_score = -1000
        for i in range(3):
            for j in range(3):
                if grille[i][j] == "vide":
                    grille[i][j] = couleur_ordi
                    score, chemin = minimax(grille, profondeur + 1, False, limite_recherche)
                    grille[i][j] = "vide"
                    if score > meilleur_score:
                        meilleur_score = score
                        meilleur_chemin = [f"{chr(65+i)}{j+1}"] + chemin
        return meilleur_score, meilleur_chemin
    else:
        meilleur_score = 1000
        for i in range(3):
            for j in range(3):
                if grille[i][j] == "vide":
                    adversaire = "noir" if couleur_ordi == "blanc" else "blanc"
                    grille[i][j] = adversaire
                    score, chemin = minimax(grille, profondeur + 1, True, limite_recherche)
                    grille[i][j] = "vide"
                    if score < meilleur_score:
                        meilleur_score = score
                        meilleur_chemin = [f"{chr(65+i)}{j+1}"] + chemin
        return meilleur_score, meilleur_chemin

def coup_ordi(grille, difficulte):
    if difficulte == 1:
        vides = [(i, j) for i in range(3) for j in range(3) if grille[i][j] == "vide"]
        l, c = choice(vides)
        grille[l][c] = couleur_ordi
        return

    limite = 2 if difficulte == 2 else 9

    meilleur_score = -1000
    meilleur_coup = (0, 0)
    chemin_ideal = []
    scores_analyse = []

    for i in range(3):
        for j in range(3):
            if grille[i][j] == "vide":
                grille[i][j] = couleur_ordi
                score, chemin = minimax(grille, 0, False, limite)
                grille[i][j] = "vide"

                nom_case = f"{chr(65+i)}{j+1}"
                scores_analyse.append((nom_case, score))

                if score > meilleur_score:
                    meilleur_score = score
                    meilleur_coup = (i, j)
                    chemin_ideal = [nom_case] + chemin

    print("\n--- RAPPORT D'ANALYSE IA ---")
    for case, s in scores_analyse:
        print(f"Coup {case} : Note = {s}")
    print(f"Suite idéale : {' -> '.join(chemin_ideal)}")
    print("----------------------------")

    l, c = meilleur_coup
    grille[l][c] = couleur_ordi

# --- IA VS IA ---

def lancer_ia_vs_ia():
    global grille, couleur_ordi, couleur_joueur
    grille = [["vide"]*3 for _ in range(3)]
    joueur_actuel = "blanc"
    etat = "non"

    print("\nDifficulté IA 1 (Blanc) : 1, 2, 3")
    diff1 = int(input("Choix : "))
    print("Difficulté IA 2 (Noir) : 1, 2, 3")
    diff2 = int(input("Choix : "))

    save_ordi = couleur_ordi
    save_joueur = couleur_joueur

    while etat == "non":
        afficher_grille(grille)
        print(f"\nTour de l'IA {joueur_actuel.upper()}...")
        time.sleep(1.5)

        couleur_ordi = joueur_actuel
        couleur_joueur = "noir" if joueur_actuel == "blanc" else "blanc"

        diff_encours = diff1 if joueur_actuel == "blanc" else diff2
        coup_ordi(grille, diff_encours)

        etat = end(grille)
        joueur_actuel = "noir" if joueur_actuel == "blanc" else "blanc"

    couleur_ordi = save_ordi
    couleur_joueur = save_joueur

    afficher_grille(grille)
    if etat == "egalite": print("\n> MATCH NUL ENTRE IA !")
    else: print(f"\n> VICTOIRE DE L'IA {etat.upper()} !")


# --- INTERFACE ET MENUS ---

def afficher_menu():
    print("\n" + "="*25 + "\n      MORPION 2026\n" + "="*25)
    print(" 1. Duel (Humain vs Humain)\n 2. Défi (Humain vs IA)\n 3. Spectacle (IA vs IA)\n 4. Quitter")
    print("="*25)
    return input("Votre choix : ")

def lancer_partie(mode_ia=False):
    global grille
    grille = [["vide"]*3 for _ in range(3)]
    joueur_actuel = "blanc"
    etat = "non"

    diff = 3
    if mode_ia:
        print("\nDifficulté : 1 (Facile), 2 (Moyen), 3 (Expert)")
        diff = int(input("Choix : "))

    while etat == "non":
        afficher_grille(grille)
        print(f"\nC'est au tour des {joueur_actuel}s !")

        if mode_ia and joueur_actuel == couleur_ordi:
            time.sleep(1)
            coup_ordi(grille, diff)
        else:
            pion_pose = False
            while not pion_pose:
                l, c = saisie()
                pion_pose = ajouter_pion(l, c, joueur_actuel)

        etat = end(grille)
        joueur_actuel = "noir" if joueur_actuel == "blanc" else "blanc"

    afficher_grille(grille)
    if etat == "egalite": print("\n> MATCH NUL !")
    else: print(f"\n> VICTOIRE DES {etat.upper()}S !")

def main():
    while True:
        choix = afficher_menu()
        if choix == "1": lancer_partie(False)
        elif choix == "2": lancer_partie(True)
        elif choix == "3": lancer_ia_vs_ia()
        elif choix == "4": break
        else: print("Option invalide.")

if __name__ == "__main__":
    main()