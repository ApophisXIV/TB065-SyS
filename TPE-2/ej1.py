import matplotlib.pyplot as plt
from utils import cos,spectrum
import numpy as np

def generate_am(carrier_freq,carrier_amp,data_freq,mu_data,duration,is_supressed_carier=False):
    x1 = cos(mu_data, data_freq, duration=duration)
    x2 = cos(carrier_amp, carrier_freq, duration=duration)
    if is_supressed_carier:
        return (x1[0],x1[1] * x2[1])
    else :
        return (x1[0], (1 + x1[1]) * x2[1])

def plot_fft_spectrum(spectrum,description = None):
    freq = spectrum[0][np.where(spectrum[0]>0)]
    magnitude = np.abs(spectrum[1][np.where(spectrum[0]>0)])
    _, ax =plt.subplots()
    markerline, stemlines, _ = ax.stem(freq, magnitude, linefmt='b-', markerfmt='bo', basefmt='r-',label=description)
    markerline.set_markersize(1)
    stemlines.set_linewidth(0.5)
    ax.set_ylabel("Amplitud")
    ax.set_xlabel("Frecuencia [Hz]")
    ax.set_xticks([4e3*i for i in range(int(freq[-1]//4e3)+1)])
    ax.set_yticks([0.05*i for i in range(21)])
    ax.grid(True, which='both', linestyle='--', linewidth=0.5)
    ax.legend(loc='upper right', facecolor='white', edgecolor='black', framealpha=1)

    plt.tight_layout()
    plt.show()
    

def run_ej1():
    durations= [2.0,2e-3,5e-3, 10e-3, 50e-3]
    for duration in durations:
        am = generate_am(8e3,1,200,0.5,duration)
        spectrum_am = spectrum(am,len(am[0]) )
        plot_fft_spectrum(spectrum_am, description=f"$|X(f)|$ - Duración: {int(duration*1e3)}ms")


# ------------------------------- n_points 1024 ------------------------------ #
    am_2ms = generate_am(8e3, 1,200,0.5,2e-3)
    spectrum_am_n_points_1024 = spectrum(am_2ms,1024)
    plot_fft_spectrum(spectrum_am_n_points_1024, description="$|X(f)|$ - Duración: $2$ ms y 1024 puntos  ")

# ------------------------------- n_points 8192 ------------------------------ #
    am_2ms = generate_am(8e3, 1,200,0.5,2e-3)
    spectrum_am_n_points_8192 = spectrum(am_2ms,8192)
    plot_fft_spectrum(spectrum_am_n_points_8192, description="$|X(f)|$ - Duración: $2$ ms y 8192 puntos  ")

# ---------------------------------- mu =0.3 --------------------------------- #
    am = generate_am(8e3,1,200,0.3,2)
    spectrum_am = spectrum(am,len(am[0]))
    plot_fft_spectrum(spectrum_am,description="$|X(f)|$ - con $\mu = 0.3$")

# ---------------------------------- mu =1 --------------------------------- #
    am = generate_am(8e3,1,200,1,2)
    spectrum_am = spectrum(am,len(am[0]))
    plot_fft_spectrum(spectrum_am, description= "$|X(f)|$ - con $\mu = 1$")


# ----------------------- señal con portadora suprimida ---------------------- #
    am_without_carrier = generate_am(8e3, 1,200,1,2, True)
    spectrum_am_without_carrier = spectrum(am_without_carrier,len(am_without_carrier[0]))
    plot_fft_spectrum(spectrum_am_without_carrier, description= "Señal AM con portadora suprimida")