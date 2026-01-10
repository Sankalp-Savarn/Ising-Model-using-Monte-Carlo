import numpy as np

from src.ising.energy import dE


def test_dE_uniform_grid():
    """On a uniform (all +1) interior point, flipping costs +8 units."""
    spins = np.ones((5, 5))
    assert dE(spins, 2, 2) == 8  # 2 * J * 1 * (4 neighbors)


def test_dE_edge_wraps():
    """Regression test: edge/corner sites must not raise IndexError.

    Before the periodic-boundary fix, a spin on the last row/column
    (e.g. i == N - 1) would try to read spins[N, j], which is out of
    bounds. This caught that bug.
    """
    spins = np.ones((5, 5))
    assert dE(spins, 4, 4) == 8  # bottom-right corner, wraps to row/col 0


if __name__ == "__main__":
    test_dE_uniform_grid()
    test_dE_edge_wraps()
    print("all tests passed")
