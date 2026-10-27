import numpy as np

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


