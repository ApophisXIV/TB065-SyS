import matplotlib.pyplot as plt
import numpy as np
import scipy.io.wavfile as wav
from scipy.signal import spectrogram



def run_ej5():
    sample_rate,data = wav.read(filename="assets/emisoras.wav")


    f, t, Sxx = spectrogram(data, sample_rate,window='hann',nperseg=256,noverlap=128)
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx + 1e-6)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequency [Hz]")
    plt.xlabel("Time [s]")
    plt.title("Espectrograma de emisoras.wav")
    plt.colorbar(label="Intensity [dB]")
    plt.show()
    