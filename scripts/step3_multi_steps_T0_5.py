"""Watch T = 0.5 order up as we let it run for longer and longer."""
import matplotlib.pyplot as plt

from src.ising.grid import init_grid
from src.ising.simulate import metropolis_step

if __name__ == "__main__":
    N = 50
    base = init_grid(N=N, seed=7)
    T = 0.5
    step_counts = [500, 1500, 3000, 5000]

    fig, axs = plt.subplots(2, 2, figsize=(10, 10))
    for ax, steps in zip(axs.flat, step_counts):
        spins = base.copy()
        for _ in range(steps):
            spins = metropolis_step(spins, T, N=N)
        ax.imshow(spins, cmap="binary")
        ax.set_title(f"{steps} steps")

    fig.suptitle(f"T = {T}: ordering over time")
    fig.savefig("plots/multi_steps_T0.5.png", dpi=150)
    plt.show()
