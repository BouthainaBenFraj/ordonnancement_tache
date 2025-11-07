import random
import math


# Données du problème

taches = ["T1", "T2", "T3", "T4", "T5"]
durees = [4, 2, 6, 3, 5]
penalites = [5, 3, 4, 2, 6]


# Fonction de coût (objectif)

def cout(solution):
    total, cumul = 0, 0
    for i in solution:
        cumul += durees[i]
        total += penalites[i] * cumul
    return total


# Génération de voisins (échange de 2 tâches)

def generer_voisins(solution):
    voisins = []
    for i in range(len(solution)):
        for j in range(i + 1, len(solution)):
            voisin = solution[:]
            voisin[i], voisin[j] = voisin[j], voisin[i]
            voisins.append(voisin)
    return voisins


# Recherche Tabou

def recherche_tabou(taille_tabou=5, max_iter=100):
    solution_courante = list(range(len(taches)))
    random.shuffle(solution_courante)
    meilleure_solution = solution_courante[:]
    meilleur_cout = cout(solution_courante)
    liste_tabou = []

    print("Solution initiale :", [taches[i] for i in solution_courante], "→ coût =", meilleur_cout)

    for iteration in range(max_iter):
        voisins = generer_voisins(solution_courante)
        meilleur_voisin = None
        meilleur_voisin_cout = math.inf

        for voisin in voisins:
            if voisin not in liste_tabou:
                c = cout(voisin)
                if c < meilleur_voisin_cout:
                    meilleur_voisin = voisin
                    meilleur_voisin_cout = c

        if meilleur_voisin is None:
            break

        solution_courante = meilleur_voisin
        liste_tabou.append(meilleur_voisin)
        if len(liste_tabou) > taille_tabou:
            liste_tabou.pop(0)

        if meilleur_voisin_cout < meilleur_cout:
            meilleure_solution = meilleur_voisin[:]
            meilleur_cout = meilleur_voisin_cout

        print(f"Itération {iteration+1:02d} : {[taches[i] for i in solution_courante]} → coût = {meilleur_voisin_cout}")

    print("\n Meilleure solution trouvée :", [taches[i] for i in meilleure_solution])
    print(" Coût total :", meilleur_cout)



# Exécution du programme

if __name__ == "__main__":
    recherche_tabou()
