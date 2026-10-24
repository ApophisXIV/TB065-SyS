import matplotlib.pyplot as plt
from utils import cos, spectrum
import scipy.io.wavfile as wav
from scipy.signal import spectrogram
import numpy as np


def plot_fft_spectrum(spectrum, description=None):
    freq = spectrum[0][np.where(spectrum[0] > 0)]
    magnitude = np.abs(spectrum[1][np.where(spectrum[0] > 0)])
    _, ax = plt.subplots()
    markerline, stemlines, _ = ax.stem(
        freq, magnitude, linefmt="b-", markerfmt="bo", basefmt="r-", label=description
    )
    markerline.set_markersize(1)
    stemlines.set_linewidth(0.5)
    ax.set_ylabel("Amplitud")
    ax.set_xlabel("Frecuencia [Hz]")
    # ax.set_xticks([4e3*i for i in range(int(freq[-1]//4e3)+1)])
    ax.grid(True, which="both", linestyle="--", linewidth=0.5)
    ax.legend(loc="upper right", facecolor="white", edgecolor="black", framealpha=1)

    plt.tight_layout()
    plt.show()


def run_ej2():

    sample_rate, data = wav.read(filename="assets/sys_2c_2026.wav")
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    data_normalized = data / (np.max(data))
    signal = (time, data_normalized)

    # ------------------------------- fft de signal ------------------------------ #

    signal_spectrum = spectrum(signal, len(signal[0]))
    # plot_fft_spectrum(signal_spectrum,"señal de audio normalizada")

    # --------------------- espectrograma con ventana de 40ms -------------------- #
    # f, t, Sxx = spectrogram(
    #     data_normalized, sample_rate, window="hann", nperseg=3840, noverlap=1920
    # )
    # Sxx = Sxx / np.max(Sxx.flatten())
    # Sxx = 10.0 * np.log10(Sxx)
    # plt.pcolormesh(t, f, Sxx, cmap="jet")
    # plt.ylabel("Frequencia [Hz]")
    # plt.xlabel("Tiempo [s]")
    # plt.ylim(top=5e3)
    # plt.title("Señal de audio 1 con ventana de 40ms")
    # plt.colorbar(label="Intensidad [dB]")
    # plt.show()

    # # --------------------- espectrograma con ventana de 5ms --------------------- #

    # f, t, Sxx = spectrogram(
    #     data_normalized, sample_rate, window="hann", nperseg=480, noverlap=240
    # )
    # Sxx = Sxx / np.max(Sxx.flatten())
    # Sxx = 10.0 * np.log10(Sxx)
    # plt.pcolormesh(t, f, Sxx, cmap="jet")
    # plt.ylabel("Frequencia [Hz]")
    # plt.xlabel("Tiempo [s]")
    # plt.ylim(top=5e3)
    # plt.title("Señal de audio 1 con ventana de 5ms")
    # plt.colorbar(label="Intensidad [dB]")
    # plt.show()

    # ---- espectrograma de la señal con ventana 5ms con mas puntos de la fft ---- #


    _, ax =plt.subplots(1,2)

    f, t, Sxx = spectrogram(
        data_normalized,
        sample_rate,
        window="hann",
        nperseg=480,
        noverlap=240,
        nfft=4098-480,
    )
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.set_ylim(top=2e3)
    plt.title("Señal de audio 1")
    plt.colorbar(label="Intensidad [dB]")
    plt.show(block = False)


    f, t, Sxx = spectrogram(
        data_normalized,
        sample_rate,
        window="hann",
        nperseg=480,
        noverlap=240,
        nfft=4096-480,
    )
    plt.show()


# 006464 color de PCB