import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.animation import FuncAnimation


def plot_tours(G, tours, new_best, positions=None, interval=500):

    # generate positions if tsplib coordinates aren't available
    if positions is None:
        positions = nx.spring_layout(G, seed=42)

    fig, ax = plt.subplots(figsize=(9, 7))

    # draw graph
    nx.draw_networkx_edges(
        G, positions,
        edge_color="lightgray",
        width=0.1,
        ax=ax
    )

    nx.draw_networkx_nodes(
        G, positions,
        node_size=35,
        node_color="steelblue",
        ax=ax
    )

    # current iteration tour
    current_line, = ax.plot(
        [],
        [],
        color="tab:blue",
        linewidth=1,
        marker="o",
        markersize=4,
        alpha=0.6,
        label="Current iteration"
    )

    # global best tour
    best_line, = ax.plot(
        [],
        [],
        color="tab:orange",
        linewidth=1.5,
        marker="o",
        markersize=4,
        label="Global best"
    )

    title = ax.set_title("Ant System (AS)", y=0.95)

    ax.axis("equal")
    ax.axis("off")
    ax.legend(loc="lower right")

    global_best_length = float("inf")

    def update(frame):

        nonlocal global_best_length

        tour = tours[frame]

        if tour is not None:

            x = [positions[node][0] for node in tour]
            y = [positions[node][1] for node in tour]

            length = sum(
                G[u][v]["weight"]
                for u, v in zip(tour[:-1], tour[1:])
            )

            # update current iteration tour
            current_line.set_data(x, y)

            # update global best tour
            if new_best[frame] or frame == len(tours) - 1:
                if length < global_best_length or frame == len(tours) - 1:
                    best_line.set_data(x, y)
                    global_best_length = length

            if frame == len(tours) - 1:
                current_line.set_data([], [])
                title.set_text(
                    f"Ant System (AS) | Final best tour: "
                    f"{global_best_length:.2f}"
                )
            else:
                title.set_text(
                    f"Ant System (AS) | Iteration {frame + 1}/{len(tours) - 1} "
                    f"| Current best: {length:.2f} "
                    f"| Global best: {global_best_length:.2f}"
                )

        else:
            current_line.set_data([], [])
            title.set_text(
                f"Ant System (AS) | Iteration {frame + 1}/{len(tours) - 1} "
                "| No valid tour"
            )

        return current_line, best_line, title

    animation = FuncAnimation(
        fig,
        update,
        frames=len(tours),
        interval=interval,
        repeat=False,
        blit=False
    )

    plt.tight_layout()
    plt.show()

    return animation


def plot_convergence(iteration_best, optimal_length=None):

    fig, ax = plt.subplots(figsize=(9, 5))

    iterations = range(1, len(iteration_best) + 1)

    # best tour per iteration
    ax.plot(
        iterations,
        iteration_best,
        label="Best tour per iteration",
        alpha=0.6
    )

    # global best tour
    global_best = [
        min(iteration_best[:i])
        for i in range(1, len(iteration_best) + 1)
    ]

    ax.plot(
        iterations,
        global_best,
        label="Global best",
        linewidth=2
    )

    if optimal_length is not None:
        ax.axhline(
            y=optimal_length,
            color="red",
            linestyle="--",
            label=f"Optimal solution ({optimal_length})"
        )

    ax.set_xlabel("Iteration")
    ax.set_ylabel("Tour length")
    ax.set_title("Ant System (AS) - Convergence")
    ax.legend()
    ax.grid()

    plt.tight_layout()
    plt.show()
