import numpy as np

from .energy import dE


def metropolis_step(spins, T, N=None):
    """Attempt one random-site spin flip using the Metropolis rule."""
    if N is None:
        N = spins.shape[0]
    x = int(np.random.uniform(0, N))
    y = int(np.random.uniform(0, N))

    E = dE(spins, x, y)
    if E <= 0 or np.random.rand() < np.exp(-E / T):
        spins[x, y] *= -1
    return spins


def run_simulation(spins, T, steps, N=None):
    """Run `steps` Metropolis updates at temperature T and return the result.

    This replaces the copy-pasted for-loops from the earlier scripts —
    every script now calls this one function instead.
    """
    spins = spins.copy()
    for _ in range(steps):
        spins = metropolis_step(spins, T, N=N)
    return spins
