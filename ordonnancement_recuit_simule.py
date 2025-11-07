import random
import math


# Données du problème

taches = ["T1", "T2", "T3", "T4", "T5"]
durees = [4, 2, 6, 3, 5]
penalites = [5, 3, 4, 2, 6]


# Fonction de coût

def cout(solution):
    total, cumul = 0, 0
    for i in solution:
        cumul += durees[i]
        total += penalites[i] * cumul
    return total


# Génération d’un voisin (échange de deux tâches)

def generer_voisin(solution):
    voisin = solution[:]
    i, j = random.sample(range(len(solution)), 2)
    voisin[i], voisin[j] = voisin[j], voisin[i]
    return voisin

# Recuit simulé

def recuit_simule(T_initial=1000, alpha=0.95, max_iter=500):
    # Solution initiale
    solution_courante = list(range(len(taches)))
    random.shuffle(solution_courante)
    meilleur_solution = solution_courante[:]
    meilleur_cout = cout(solution_courante)
    T = T_initial

    print("Solution initiale :", [taches[i] for i in solution_courante], "→ coût =", meilleur_cout)

    for iteration in range(max_iter):
        voisin = generer_voisin(solution_courante)
        delta = cout(voisin) - cout(solution_courante)

        # Si meilleure, on accepte
        if delta < 0:
            solution_courante = voisin
        # Sinon, on l'accepte avec une probabilité e^(-delta/T)
        elif random.random() < math.exp(-delta / T):
            solution_courante = voisin

        # Mise à jour du meilleur global
        if cout(solution_courante) < meilleur_cout:
            meilleur_solution = solution_courante[:]
            meilleur_cout = cout(solution_courante)

        # Refroidissement
        T *= alpha

        if iteration % 50 == 0 or iteration == max_iter - 1:
            print(f"Iteration {iteration:03d} : {[taches[i] for i in solution_courante]} → coût = {cout(solution_courante):.2f} | Température = {T:.2f}")

    print("\n Meilleure solution trouvée :", [taches[i] for i in meilleur_solution])
    print(" Coût total :", meilleur_cout)



# Exécution du programme

if __name__ == "__main__":
    recuit_simule()
