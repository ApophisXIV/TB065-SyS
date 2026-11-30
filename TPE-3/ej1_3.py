from utils import *
import numpy as np
import scipy.io.wavfile as wav




def generate_and_plot_am_spectrogram(signal,sample_rate):
    am_signal = generate_am(8e3, 1, signal, 0.8, sample_rate)
    nperseg = 8192
    plot_spectrogram(
        signal=am_signal,
        sample_rate=sample_rate,
        nperseg=nperseg,
        noverlap=nperseg *0.95,
        y_min=2e3,
        y_lim=14e3,
        description="Señal de AM",
        v_max=-40,
        v_min=-80,
    )

def generate_and_plot_fm_spectrogram(signal,sample_rate,k_f,nperseg,y_min,y_max,y_step):
    delta_f = k_f * np.max(signal[1])
    signal_fm = generate_fm(12e3, delta_f=delta_f, signal=signal)
    y_ticks = np.arange(y_min,y_max,y_step)
    plot_spectrogram(
        signal=signal_fm,
        sample_rate=sample_rate,
        nperseg=nperseg,
        noverlap=nperseg *0.95,
        y_ticks=y_ticks,
        y_min=y_min,
        y_lim=y_max,
        nfft=nperseg * 2,
        description=f"Señal de FM con $k_f = {k_f / 1000:.0f}$kHz ",
        v_min=-10,
        v_max=-80
    )


def run_ej1_3():
    sample_rate, data = wav.read(filename="assets/sys_2c_2026.wav")
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    data_normalized = data / (np.max(np.abs(data)))
    signal = (time, data_normalized)

    # --------------------------------- señal AM --------------------------------- #
    # generate_and_plot_am_spectrogram(signal=signal,sample_rate=sample_rate)

    # -------------------- Señal FM con k_f = 1e3 y k_f = 5e3 -------------------- #

    # generate_and_plot_fm_spectrogram(signal=signal,sample_rate=sample_rate,k_f=1e3,nperseg=3400,y_min=7e3,y_max=17e3,y_step=1e3)
    # generate_and_plot_fm_spectrogram(signal=signal,sample_rate=sample_rate,k_f=5e3,nperseg=2048,y_min=2e3,y_max=22e3,y_step=2e3)
 



