import numpy as np
import scipy.io.wavfile as wav
from utils import plot_fft_spectrum,plot_spectrogram,spectrum


def create_signal(data,sample_rate, is_normalized = False):
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    if is_normalized:
        data = data / (np.max(np.abs(data)))
    return time, data, sample_rate
    

def run_ej4():
    sample_rate, data = wav.read(filename="assets/multiplex.wav")
    signal = create_signal(data,sample_rate=sample_rate)

    signal_spectrum = spectrum(signal=signal,n_points=len(signal[0]))

    x_ticks = np.arange(500,3e4,1500)
    plot_fft_spectrum(signal_spectrum,max_freq=30e3,x_ticks=x_ticks,description="Espectro de la señal de multiplex.wav")
    nperseg =8192*4
    x_ticks = np.arange(1000,6e4,1500)
    plot_spectrogram(signal=signal,sample_rate=sample_rate,nperseg = nperseg,noverlap=nperseg*0.90,y_lim=60e3,y_ticks=x_ticks,description = "espectrograma de multiplex.wav",v_min=-50, v_max=30)

    

