import matplotlib.pyplot as plt


def plot_grid(spins, title="Spin configuration", ax=None):
    """Plot a spin grid with imshow (black = +1, white = -1)."""
    if ax is None:
        _, ax = plt.subplots()
    ax.imshow(spins, cmap="binary")
    ax.set_title(title)
    return ax
