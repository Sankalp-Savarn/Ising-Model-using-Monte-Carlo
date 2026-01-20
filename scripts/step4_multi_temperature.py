"""Compare the steady-state pattern across several temperatures."""
import matplotlib.pyplot as plt

from src.ising.grid import init_grid
from src.ising.simulate import run_simulation

if __name__ == "__main__":
    N = 50
    base = init_grid(N=N, seed=7)
    temperatures = [0.5, 1, 2, 2.5, 4]
    steps = 5000

    fig, axs = plt.subplots(1, len(temperatures), figsize=(25, 5))
    for ax, T in zip(axs, temperatures):
        spins = run_simulation(base, T, steps, N=N)
        ax.imshow(spins, cmap="binary")
        ax.set_title(f"T = {T}")

    fig.savefig("plots/multi_temperature.png", dpi=150)
    plt.show()
