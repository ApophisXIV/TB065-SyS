from utils import *
import numpy as np
import scipy.io.wavfile as wav



def ej1_2a_fm_2():
    m_t = cos(amplitude=1, frequency=2, duration=5)
    fm_signal = generate_fm(carrier_freq=1e3, delta_f=300, signal=m_t)

    # --------------------------- espectro de la señal --------------------------- #
    spectrum_signal = spectrum(fm_signal, len(fm_signal[0]))
    y_ticks_spectrum = np.arange(start=0, stop=1.05, step=0.05)
    min_freq,max_freq =600,1.4e3
    x_ticks = np.arange(min_freq, max_freq, 40)

    plot_fft_spectrum(spectrum_signal,min_freq=min_freq,max_freq=max_freq,x_ticks=x_ticks,y_ticks=y_ticks_spectrum,description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 2$Hz",)
    # ------------------------- espectrograma de la señal ------------------------ #
    y_ticks = np.arange(start=0, stop=2.5e3, step=500)
    nperseg = 1250
    plot_spectrogram(
        fm_signal,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg *0.95,
        nfft=nperseg*15,
        y_ticks=y_ticks,
        y_lim=2e3,
        x_lim=1,
        description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 2$Hz",
        v_min=-90,
        v_max=0,
    )
    # ---------------------------- escribir en el ,wav --------------------------- #
    data = np.astype(fm_signal[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_2Hz_deltaf_300.wav", SAMPLE_RATE, data)

def ej1_2a_fm_100():
    m_t = cos(amplitude=1, frequency=100, duration=5)
    fm_signal = generate_fm(carrier_freq=1e3, delta_f=300, signal=m_t)

    # --------------------------- espectro de la señal --------------------------- #

    spectrum_signal = spectrum(fm_signal, len(fm_signal[0]))
    y_ticks_spectrum = np.arange(start=0, stop=1.05, step=0.05)
    min_freq,max_freq =200,1.8e3
    x_ticks = np.arange(min_freq, max_freq,100 )

    plot_fft_spectrum(spectrum_signal,min_freq=min_freq,max_freq=max_freq,x_ticks=x_ticks,y_ticks=y_ticks_spectrum,description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 100$Hz",)

    # ------------------------- espectrograma de la señal ------------------------ #
    y_ticks = np.arange(start=0, stop=2e3, step=500)
    nperseg = 390
    plot_spectrogram(
        fm_signal,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg *0.98,
        nfft=nperseg*20,
        y_ticks=y_ticks,
        y_lim=2e3,
        x_lim=50e-3,
        description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 100$Hz",
        v_min=-50,
        v_max=-20,
    )
    # ---------------------------- escribir en el ,wav --------------------------- #
    data = np.astype(fm_signal[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_300.wav", SAMPLE_RATE, data)

def ej1_2a_fm_500():
    m_t = cos(amplitude=1, frequency=500, duration=5)
    fm_signal = generate_fm(carrier_freq=1e3, delta_f=300, signal=m_t)

    # --------------------------- espectro de la señal --------------------------- #
    spectrum_signal = spectrum(fm_signal, len(fm_signal[0]))
    y_ticks_spectrum = np.arange(start=0, stop=1.05, step=0.05)
    min_freq,max_freq =0,2.2e3
    x_ticks = np.arange(min_freq, max_freq, 100)

    plot_fft_spectrum(spectrum_signal,min_freq=min_freq,max_freq=max_freq,x_ticks=x_ticks,y_ticks=y_ticks_spectrum,description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 500$Hz",)
    # ------------------------- espectrograma de la señal ------------------------ #
    y_ticks = np.arange(start=0, stop=2.5e3, step=500)
    nperseg = 242
    plot_spectrogram(
        fm_signal,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg *0.99,
        nfft=nperseg*30,
        y_ticks=y_ticks,
        y_lim=2e3,
        x_lim=10e-3,
        description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 500$Hz",
        v_min=-40,
        v_max=-31,
    )
    # ---------------------------- escribir en el ,wav --------------------------- #
    data = np.astype(fm_signal[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_500Hz_deltaf_300.wav", SAMPLE_RATE, data)


def run_ej1_2a():
    # -------------------------- punto 2 delta_f = 300Hz ------------------------- #
    # ej1_2a_fm_2()
    ej1_2a_fm_100()
    # ej1_2a_fm_500()