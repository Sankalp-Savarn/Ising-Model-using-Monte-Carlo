def dE(spins, i, j, J=1):
    """Energy change if the spin at (i, j) is flipped."""
    s = spins[i, j]
    neighbors = (
        spins[i + 1, j]
        + spins[i - 1, j]
        + spins[i, j + 1]
        + spins[i, j - 1]
    )
    return 2 * J * s * neighbors
