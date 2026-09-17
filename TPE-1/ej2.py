import matplotlib.pyplot as plt

from utils import cos


def run_ej2():
    x1 = cos(1, 5)
    x2 = cos(0.5, 20)
    x3 = (x1[0], x1[1] + x2[1])

    signals = [x1, x2, x3]
    labels = ["A=1 ; f=5Hz", "A=0.5 ; f=20Hz", "Suma de cosenos"]
    colors = ['r', 'g', 'b']

    _, axs = plt.subplots(3, 1, figsize=(10, 8))

    for (sgn, label, ax, c) in zip(signals, labels, axs, colors):
        ax.plot(*sgn, color=c, label=label)
        ax.set_ylabel("Amplitud")
        ax.set_xlabel("Tiempo [s]")
        ax.set_yticks([-2.0, -1.5, -1.0, -0.5, 0, 0.5, 1.0, 1.5, 2.0])
        ax.grid(True, which='both', linestyle='--', linewidth=0.5)
        ax.legend(loc='upper right', facecolor='white', edgecolor='black', framealpha=1)

    plt.tight_layout()
    plt.show()
