import matplotlib.pyplot as plt
import matplotlib.style as mplstyle

def config_plots():
    plt.style.use("bmh")
    params = {
        "ytick.color": "black",
        "xtick.color": "black",
        "axes.labelcolor": "black",
        "axes.edgecolor": "black",
        "text.usetex": True,
        "font.family": "serif",
        "font.serif": ["Computer Modern Serif"],
        "font.size": 16,
    }
    plt.rcParams.update(params)