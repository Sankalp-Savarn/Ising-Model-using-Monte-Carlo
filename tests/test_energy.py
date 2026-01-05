import numpy as np

from src.ising.energy import dE


def test_dE_uniform_grid():
    """On a uniform (all +1) interior point, flipping costs +8 units."""
    spins = np.ones((5, 5))
    assert dE(spins, 2, 2) == 8  # 2 * J * 1 * (4 neighbors)


if __name__ == "__main__":
    test_dE_uniform_grid()
    print("test_dE_uniform_grid passed")
