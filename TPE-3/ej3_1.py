import numpy as np
from utils import *
from scipy.signal import lfilter,freqz,tf2zpk

import matplotlib.pyplot as plt

def plot_polos_ceros(b, a, titulo="Diagrama de polos y ceros"):
    z, p, _ = tf2zpk(b, a)

    fig, ax = plt.subplots(figsize=(5.5, 5.5))

    # Círculo unitario y ejes
    theta = np.linspace(0, 2 * np.pi, 300)
    ax.plot(
        np.cos(theta),
        np.sin(theta),
        "k--",
        alpha=0.5,
        label="Círculo unitario",
    )
    ax.axhline(0, color="gray", lw=0.8)
    ax.axvline(0, color="gray", lw=0.8)


    # Ceros (círculos huecos) y polos (cruces)
    ax.scatter(
        np.real(z),
        np.imag(z),
        s=100,
        facecolors="none",
        edgecolors="tab:blue",
        lw=2,
        label="Ceros",
    )
    ax.scatter(
        np.real(p),
        np.imag(p),
        s=100,
        marker="x",
        color="tab:red",
        lw=2,
        label="Polos",
    )

    ax.set_aspect("equal")
    ax.set_xlim([-1.4, 1.4])
    ax.set_ylim([-1.4, 1.4])
    ax.set_xlabel("Re(z)")
    ax.set_ylabel("Im(z)")
    ax.set_title(titulo)
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper right", facecolor="white", edgecolor="black", framealpha=1)

    plt.tight_layout()
    plt.show()

def test_derivator():
    _,_,f,H = derivator()
    h_ideal = 2* np.pi*f

    plt.plot(f,np.abs(H), label="Derivador discreto")
    plt.plot(f,h_ideal,ls="--",label="Deriavador ideal")
    plt.ylabel("Amplitud")
    plt.xlabel("Frecuencia")
    plt.legend()
    plt.show()
    
    a,b,_,_ = derivator()
    plot_polos_ceros(b, a, titulo="Polos y ceros del derivador discreto")
    

def run_ej3_1():
    test_derivator()
    





