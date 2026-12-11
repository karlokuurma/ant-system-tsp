import random as rn
import numpy as np
import networkx as nx
import tsplib95


problem = tsplib95.load("instances/problem.tsp") # input problem path
G = problem.get_graph(normalize=True)

# convert to distance matrix
M = nx.to_numpy_array(
    G,
    nodelist=range(len(G.nodes)),
    weight="weight",
    nonedge=np.inf
)


# variables
n = M.shape[0]           # number of nodes
initial_pheromone = 0.1               
num_ants = 50                
evaporation_rate = 0.7             
num_iterations = 50
pheromone_constant = 50
alpha = 1               # higher value gives more weight to pheromones
beta = 3                # higher value gives more weight to distance


# pheromone matrix
pheromones = np.where(M == np.inf, 0, initial_pheromone)

best_tour_length = np.inf
best_tour = None

def ant_tour(start_node):
    tour = np.full(n + 1, -1, dtype=int) # initialize tour
    tour[0] = start_node
    initial_node = start_node

    for tour_step in range(1, n):
        possible_next_nodes = (
            np.where((M[start_node] != np.inf) &
                     (~np.isin(np.arange(n), tour[:tour_step]))))[0]

        if possible_next_nodes.size == 0:
            return None

        transition_probabilities = (
            pheromones[start_node, possible_next_nodes] ** alpha 
            * (1 / M[start_node, possible_next_nodes]) ** beta
            )

        probability_sum = transition_probabilities.sum()

        if probability_sum == 0:
            return None

        transition_probabilities /= probability_sum

        next_node = np.random.choice(possible_next_nodes,
                                      p=transition_probabilities)
        tour[tour_step] = next_node
        start_node = next_node

    if M[start_node, initial_node] != np.inf:
        tour[-1] = initial_node
        return tour
    return None

def tour_length(tour):
    return np.sum(M[tour[:-1], tour[1:]])

def update_pheromones():
    global pheromones
    pheromone_delta = np.zeros_like(pheromones)
    for ant in ants.values():
        tour = ant["tour"]
        if tour is None:
            continue
        for edge_index in range(n):
            pheromone_delta[tour[edge_index], tour[edge_index + 1]] \
                += pheromone_constant / ant["length"]

    pheromones = evaporation_rate * pheromones + pheromone_delta


# main loop
for iteration in range(num_iterations):

    # create ants
    ants = {ant_id: {"start_node": rn.randint(0, n - 1),
                       "tour": None, "length": np.inf}
            for ant_id in range(1, num_ants + 1)}

    for ant in ants.values():
        start_node = ant["start_node"]
        tour = ant_tour(start_node)

        if tour is not None:
            length = tour_length(tour)
            (ant["tour"],
             ant["length"]) = tour, length

            if length < best_tour_length:
                best_tour_length = length
                best_tour = tour.copy()

    print("Best tour yet: ", best_tour_length)
    update_pheromones()


print("Length of the best tour: ", best_tour_length)
print("Best tour: ", best_tour)
