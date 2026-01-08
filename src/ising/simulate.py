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
