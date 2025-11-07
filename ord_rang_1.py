import random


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


# Génération de la population initiale

def generer_population(taille_pop):
    population = []
    for _ in range(taille_pop):
        individu = list(range(len(taches)))
        random.shuffle(individu)
        population.append(individu)
    return population


# Sélection par rang

def selection_par_rang(population):
    # On trie la population par coût croissant
    population_triee = sorted(population, key=cout)
    taille = len(population)
    # Affecter une probabilité selon le rang (meilleur = proba plus forte)
    rangs = list(range(1, taille + 1))
    total = sum(rangs)
    probs = [r / total for r in rangs]  # plus le rang est grand → meilleure chance
    cumul, current = [], 0
    for p in probs:
        current += p
        cumul.append(current)
    r = random.random()
    for i, seuil in enumerate(cumul):
        if r <= seuil:
            return population_triee[i]
    return population_triee[-1]


# Croisement à un point

def croisement_1_point(parent1, parent2):
    n = len(parent1)
    point = random.randint(1, n - 2)
    enfant1 = parent1[:point] + [x for x in parent2 if x not in parent1[:point]]
    enfant2 = parent2[:point] + [x for x in parent1 if x not in parent2[:point]]
    return enfant1, enfant2


# Mutation simple

def mutation(individu, taux_mut=0.1):
    if random.random() < taux_mut:
        i, j = random.sample(range(len(individu)), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu

# Algorithme génétique principal

def algorithme_genetique(nb_gen=100, taille_pop=10, taux_mut=0.1):
    population = generer_population(taille_pop)
    meilleur = min(population, key=cout)
    meilleur_cout = cout(meilleur)

    print("Population initiale :")
    for ind in population:
        print([taches[i] for i in ind], "→ coût =", cout(ind))
    print("----------------------------------------------------")

    for gen in range(nb_gen):
        nouvelle_pop = []
        for _ in range(taille_pop // 2):
            # Sélection par rang
            parent1 = selection_par_rang(population)
            parent2 = selection_par_rang(population)

            # Croisement à un point
            enfant1, enfant2 = croisement_1_point(parent1, parent2)

            # Mutation
            enfant1 = mutation(enfant1, taux_mut)
            enfant2 = mutation(enfant2, taux_mut)

            nouvelle_pop.append(enfant1)
            nouvelle_pop.append(enfant2)

        population = nouvelle_pop
        candidat = min(population, key=cout)
        if cout(candidat) < meilleur_cout:
            meilleur = candidat
            meilleur_cout = cout(candidat)

        if gen % 10 == 0 or gen == nb_gen - 1:
            print(f"Génération {gen:03d} → meilleur coût = {meilleur_cout}")

    print("\n Meilleure solution trouvée :", [taches[i] for i in meilleur])
    print(" Coût total :", meilleur_cout)

# Exécution

if __name__ == "__main__":
    algorithme_genetique(nb_gen=80, taille_pop=10, taux_mut=0.2)
