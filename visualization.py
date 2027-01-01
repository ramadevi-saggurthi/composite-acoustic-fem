"""Plotting helpers will be added after validated result data is available."""


def plot_frequency_response(frequency, response, *, xlabel="Frequency (Hz)", ylabel="Response"):
    """Plot a supplied frequency-response series."""
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.plot(frequency, response)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True)
    fig.tight_layout()
    return fig, ax
