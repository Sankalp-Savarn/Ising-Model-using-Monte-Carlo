"""Quick manual check: does the grid look like random noise?"""
import matplotlib.pyplot as plt

from src.ising.grid import init_grid
from src.ising.visualize import plot_grid

if __name__ == "__main__":
    spins = init_grid(N=50, seed=42)
    plot_grid(spins, title="Initial random configuration")
    plt.show()
