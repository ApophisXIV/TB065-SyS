import matplotlib.pyplot as plt
from utils import PI, cos


def run_ej1():
    x1 = cos(1, 5)
    x2 = cos(2, 5)
    x3 = cos(1, 10)
    x4 = cos(1, 5,phase=PI / 2)

    signals = [x1, x2, x3, x4]
    labels = ["$x_1(t)$ ; A=1 ; f=5Hz", "$x_2(t)$ ; A=2 ; f=5Hz", "$x_3(t)$ ; A=1 ; f=10Hz", "$x_4(t)$ ; A=1 ; f=5Hz ; $\\phi=\\pi/2$"]
    colors = ['r', 'g', 'b', 'm']

    _, axs = plt.subplots(4, 1, figsize=(10, 8))

    for (sgn, label, ax, c) in zip(signals, labels, axs, colors):
        ax.plot(*sgn, color=c, label=label)
        ax.set_ylabel("Amplitud")
        ax.set_xlabel("Tiempo [s]")
        ax.set_ylim(-2.5, 2.5)
        ax.set_yticks([-2, -1, 0, 1, 2])
        ax.grid(True, which='both', linestyle='--', linewidth=0.5)
        ax.legend(loc='upper right', facecolor='white', edgecolor='black', framealpha=1)

    plt.tight_layout()
    plt.show()
