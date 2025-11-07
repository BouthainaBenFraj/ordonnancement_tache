import random


# Données du problème

taches = ["T1", "T2", "T3", "T4", "T5"]
durees = [4, 2, 6, 3, 5]
penalites = [5, 3, 4, 2, 6]

# Fonction objectif : coût total pondéré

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

# Sélection par roulette (Roulette Wheel Selection)

def selection_roulette(population):
    couts = [cout(ind) for ind in population]
    fitness = [1 / (1 + c) for c in couts]  # minimisation → inverser le coût
    total_fit = sum(fitness)
    probs = [f / total_fit for f in fitness]

    cumul, current = [], 0
    for p in probs:
        current += p
        cumul.append(current)
    r = random.random()
    for i, seuil in enumerate(cumul):
        if r <= seuil:
            return population[i]
    return population[-1]


# Croisement à deux points

def croisement_2_points(parent1, parent2):
    n = len(parent1)
    p1, p2 = sorted(random.sample(range(1, n - 1), 2))

    # Enfant 1
    enfant1 = [-1] * n
    enfant1[p1:p2] = parent1[p1:p2]
    pos = p2
    for g in parent2:
        if g not in enfant1:
            if pos >= n:
                pos = 0
            enfant1[pos] = g
            pos += 1

    # Enfant 2
    enfant2 = [-1] * n
    enfant2[p1:p2] = parent2[p1:p2]
    pos = p2
    for g in parent1:
        if g not in enfant2:
            if pos >= n:
                pos = 0
            enfant2[pos] = g
            pos += 1

    return enfant1, enfant2

# Mutation simple (échange de deux gènes)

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
            # Sélection
            parent1 = selection_roulette(population)
            parent2 = selection_roulette(population)

            # Croisement à 2 points
            enfant1, enfant2 = croisement_2_points(parent1, parent2)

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
