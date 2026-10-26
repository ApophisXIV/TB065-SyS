import matplotlib.pyplot as plt
from utils import cos, spectrum
import scipy.io.wavfile as wav
from scipy.signal import spectrogram
import numpy as np


def run_ej3():

    sample_rate, data = wav.read(filename="assets/sys_2c_2026.wav")
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    data_normalized = data / (np.max(data))
    signal = (time, data_normalized)


    x1 = cos(1, 8e3, duration=len(data) / sample_rate)
    modulated_signal = (signal[0], (1 + 0.8 * signal[1]) * x1[1])


    v = modulated_signal[1]*x1[1] 