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


# Génération d’une population initiale

def generer_population(taille_pop):
    population = []
    for _ in range(taille_pop):
        individu = list(range(len(taches)))
        random.shuffle(individu)
        population.append(individu)
    return population


# Sélection par roulette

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


# Croisement uniforme

def croisement_uniforme(parent1, parent2):
    n = len(parent1)
    masque = [random.randint(0, 1) for _ in range(n)]

    enfant1, enfant2 = [-1] * n, [-1] * n
    # Copier selon le masque
    for i in range(n):
        if masque[i] == 1:
            enfant1[i] = parent1[i]
            enfant2[i] = parent2[i]

    # Compléter les gènes manquants
    def completer(enfant, parent):
        pos = 0
        for g in parent:
            if g not in enfant:
                while enfant[pos] != -1:
                    pos += 1
                enfant[pos] = g
        return enfant

    enfant1 = completer(enfant1, parent2)
    enfant2 = completer(enfant2, parent1)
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
            # Sélection
            parent1 = selection_roulette(population)
            parent2 = selection_roulette(population)

            # Croisement uniforme
            enfant1, enfant2 = croisement_uniforme(parent1, parent2)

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
