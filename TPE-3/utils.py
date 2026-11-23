import numpy as np
from scipy.integrate import cumulative_trapezoid as integrate_signal
from scipy.signal import spectrogram, butter, sosfiltfilt
import matplotlib.pyplot as plt 
from matplotlib.ticker import MultipleLocator


SAMPLE_RATE = 96000
DURATION = 1.0
PI = np.pi


def cos(amplitude, frequency, phase=0.0, duration=DURATION, sample_rate=SAMPLE_RATE):
    t = np.arange(0, duration, 1 / sample_rate)
    x = amplitude * np.cos(2 * np.pi * frequency * t + phase)
    return t,x

def spectrum(signal, n_points,is_normalized=True):
    data_fft = np.fft.fft(signal[1], n= n_points)
    if is_normalized :
        data_fft = data_fft/max(np.abs(data_fft))
    freqs = np.fft.fftfreq(n_points, 1/ SAMPLE_RATE)
    return freqs, data_fft

def plot_signal(signal, x_min = 0, x_max = None, label = None):

    if x_max is not None:
        mask = (signal[0]< x_max) & (signal[0]>x_min)
    else:
        mask = signal[0]>x_min
    
    signal = (signal[0][np.where(mask)],signal[1][np.where(mask)])
    
    plt.plot(*signal, label= label)
    if label is not None:
        plt.legend(loc='upper right', facecolor='white', edgecolor='black', framealpha=1)
    plt.tight_layout()
    plt.show()

def plot_fft_spectrum(
    spectrum, max_freq, min_freq=0, x_ticks=None, y_ticks=None, description=None
):
    freq = spectrum[0][np.where((spectrum[0] > 0) & (spectrum[0] < max_freq))]
    magnitude = np.abs(
        spectrum[1][np.where((spectrum[0] > 0) & (spectrum[0] < max_freq))]
    )
    _, ax = plt.subplots()
    markerline, stemlines, _ = ax.stem(
        freq, magnitude, linefmt="b-", markerfmt="bo", basefmt="r-", label=description
    )
    markerline.set_markersize(1)
    stemlines.set_linewidth(1)
    ax.set_ylabel("Amplitud")
    ax.set_xlabel("Frecuencia [Hz]")
    ax.set_xlim(xmin=min_freq, xmax=max_freq)

    if x_ticks is not None:
        ax.set_xticks(x_ticks)
        # ax.set_xticks([2*i for i in range(int(freq[-1]//2)+1)])
    if y_ticks is not None:
        ax.set_yticks(y_ticks)
        # ax.set_yticks([0.05*i for i in range(21)])
    ax.xaxis.set_minor_locator(MultipleLocator(20))
    ax.tick_params(axis="both", which="major", length=6)
    # ax.grid(which='major',linewidth = 2)
    ax.grid(True, which="both", linestyle="--", linewidth=0.5)
    ax.legend(loc="upper right", facecolor="white", edgecolor="black", framealpha=1)

    plt.tight_layout()
    plt.show()


def plot_spectrogram(signal, sample_rate, nperseg = None, noverlap= None, offset_sxx = 1e-3,y_min =0, y_lim = None,y_ticks = None,nfft=None, description = None):
    f, t, Sxx = spectrogram(
        signal[1], sample_rate, window="hann", nperseg=nperseg,noverlap=noverlap, nfft=nfft
    )
    
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx+offset_sxx)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.grid(linestyle='--', linewidth=0.5, color= "white")
    if y_lim is not None:
        plt.ylim(bottom = y_min,top = y_lim)
        # plt.ylim(top=36e3)
    if y_ticks is not None:
        plt.yticks(y_ticks)
        # plt.yticks([2e3*i for i in range(18)])
    if description is not None:
        plt.title(description)
    plt.colorbar(label="Intensidad [dB]")
    plt.show()

def generate_am(carrier_freq,carrier_amp,signal,mu_data,sample_rate = SAMPLE_RATE,is_supressed_carier=False):
    x1 = cos(carrier_amp, carrier_freq, duration=len(signal[1])/sample_rate)
    if is_supressed_carier:
        return (signal[0],mu_data * signal[1] * x1[1])
    else :
        return (signal[0], (1 + mu_data * signal[1]) * x1[1])

def generate_fm(carrier_freq,delta_f,signal):
    k_f = delta_f/max(np.abs(signal[1]))
    integrated_signal = integrate_signal(signal[1],signal[0], initial=0)
    signal_fm = np.cos(2 * np.pi * carrier_freq * signal[0] + 2 * np.pi * k_f * integrated_signal)
    return (signal[0], signal_fm)
