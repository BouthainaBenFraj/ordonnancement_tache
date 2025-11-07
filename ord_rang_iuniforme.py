import random

# Données
# Liste des durées des tâches
taches = [3, 5, 2, 7, 4, 6]
nb_taches = len(taches)
taille_population = 8
nb_generations = 50
prob_mutation = 0.2

#  Fonctions
def generer_individu():
    """Crée une permutation aléatoire des tâches"""
    individu = list(range(nb_taches))
    random.shuffle(individu)
    return individu

def calculer_cout(individu):
    """Le coût = somme cumulée des durées (makespan simulé)"""
    temps_total = 0
    temps_courant = 0
    for t in individu:
        temps_courant += taches[t]
        temps_total += temps_courant
    return temps_total

def evaluation_population(population):
    """Évalue la fitness de chaque individu"""
    return [(ind, calculer_cout(ind)) for ind in population]

def selection_rang(population_eval):
    """Sélection par rang"""
    population_eval.sort(key=lambda x: x[1])  # Tri croissant (plus petit coût = meilleur)
    ranks = list(range(1, len(population_eval) + 1))
    total = sum(ranks)
    probabilites = [r / total for r in reversed(ranks)]
    return random.choices(
        [ind for ind, _ in population_eval],
        weights=probabilites,
        k=2
    )

def croisement_uniforme(parent1, parent2):
    """Croisement uniforme pour permutation"""
    masque = [random.randint(0, 1) for _ in range(nb_taches)]
    enfant = [-1] * nb_taches
    # Copier les gènes du parent1 selon le masque
    for i in range(nb_taches):
        if masque[i] == 1:
            enfant[i] = parent1[i]
    # Compléter avec les gènes manquants du parent2
    position = 0
    for g in parent2:
        if g not in enfant:
            while enfant[position] != -1:
                position += 1
            enfant[position] = g
    return enfant

def mutation(individu):
    """Mutation par échange de deux positions"""
    if random.random() < prob_mutation:
        i, j = random.sample(range(nb_taches), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu

#  Algorithme principal
population = [generer_individu() for _ in range(taille_population)]

for generation in range(nb_generations):
    population_eval = evaluation_population(population)
    nouvelle_population = []

    for _ in range(taille_population // 2):
        parent1, parent2 = selection_rang(population_eval)
        enfant1 = croisement_uniforme(parent1, parent2)
        enfant2 = croisement_uniforme(parent2, parent1)
        enfant1 = mutation(enfant1)
        enfant2 = mutation(enfant2)
        nouvelle_population.extend([enfant1, enfant2])

    population = nouvelle_population

# Résultat
population_eval = evaluation_population(population)
meilleur_individu, meilleur_cout = min(population_eval, key=lambda x: x[1])
print("Meilleur ordre des tâches :", meilleur_individu)
print("Coût total :", meilleur_cout)
