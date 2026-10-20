import matplotlib.pyplot as plt
import numpy as np
import scipy.io.wavfile as wav
from scipy.fft import fftshift
from scipy.signal import spectrogram


def run_ej5():
    sample_rate,data = wav.read(filename="assets/emisoras.wav")


    f, t, Sxx = spectrogram(data, sample_rate,window='hann',scaling="spectrum",mode="magnitude")
    # normalize the spectrogram
    Sxx = Sxx / np.max(Sxx.flatten())
    plt.pcolormesh(t, f, Sxx, shading="gouraud")
    plt.ylabel("Frequency [Hz]")
    plt.xlabel("Time [s]")
    plt.title("Spectrograma de emisoras.wav")
    plt.colorbar(label="Intensity [dB]")
    plt.show()
    