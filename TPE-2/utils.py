import numpy as np
from scipy.signal import spectrogram, butter, sosfiltfilt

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

def low_pass_filter(signal, cut_freq, sample_rate,n=4):
    sos = butter(N=n, Wn=cut_freq, btype="lowpass", output="sos", fs=sample_rate)
    return signal[0], sosfiltfilt(sos, signal[1])


def signal_multiplier(sgn1,sgn2):
    return sgn1[0],sgn1[1]*sgn2[1]

def remove_dc(signal):
    return signal[0], signal[1] - np.mean(signal[1])

def demodulation_am(am_signal, carrier_freq, carrier_phase, cut_freq, sample_rate,n_lpf =4):
    x1 = cos(
        1, carrier_freq, duration=len(am_signal[0]) / sample_rate, phase=carrier_phase
    )
    v_t = signal_multiplier(am_signal, x1)
    v_filtered = low_pass_filter(v_t, cut_freq, sample_rate,n_lpf)
    m_hat = remove_dc(v_filtered)
    return m_hat

def generate_am(carrier_freq,carrier_amp,signal,mu_data,sample_rate = SAMPLE_RATE, carrier_phase =0,is_supressed_carier=False):
    x1 = cos(carrier_amp, carrier_freq, carrier_phase, duration=len(signal[1])/sample_rate)
    if is_supressed_carier:
        return (signal[0],mu_data * signal[1] * x1[1])
    else :
        return signal[0], (1 + mu_data * signal[1]) * x1[1]


