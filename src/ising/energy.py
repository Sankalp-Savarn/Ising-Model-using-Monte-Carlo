def dE(spins, i, j, J=1):
    """
    Energy change if the spin at (i, j) is flipped.

    Uses periodic boundary conditions (the grid wraps around like a
    torus), so a spin on the last row/column treats the first
    row/column as its neighbor.
    """
    N = spins.shape[0]
    s = spins[i, j]
    neighbors = (
        spins[(i + 1) % N, j]
        + spins[(i - 1) % N, j]
        + spins[i, (j + 1) % N]
        + spins[i, (j - 1) % N]
    )
    return 2 * J * s * neighbors
