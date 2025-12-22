import numpy as np


def init_grid(N=50, seed=None):
    """Create an N x N grid of spins, each randomly +1 (up) or -1 (down)."""
    if seed is not None:
        np.random.seed(seed)
    return np.random.choice([-1, 1], size=(N, N), p=[0.5, 0.5])
