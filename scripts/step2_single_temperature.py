"""Run a small number of Metropolis steps at one temperature and look."""
import matplotlib.pyplot as plt

from src.ising.grid import init_grid
from src.ising.simulate import metropolis_step
from src.ising.visualize import plot_grid

if __name__ == "__main__":
    spins = init_grid(N=50, seed=1)
    T = 0.5
    for _ in range(500):
        spins = metropolis_step(spins, T)
    plot_grid(spins, title=f"T = {T} after 500 steps")
    plt.show()
