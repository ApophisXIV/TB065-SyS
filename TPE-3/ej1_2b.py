from utils import *
import numpy as np
import scipy.io.wavfile as wav



def ej1_2b_delta_f_30():
    m_t = cos(amplitude=1, frequency=100, duration=5)
    fm_signal = generate_fm(carrier_freq=1e3, delta_f=30, signal=m_t)

    # --------------------------- espectro de la señal --------------------------- #
    spectrum_signal = spectrum(fm_signal, len(fm_signal[0]))
    y_ticks_spectrum = np.arange(start=0, stop=1.05, step=0.05)
    min_freq,max_freq =600,1.4e3
    x_ticks = np.arange(min_freq, max_freq, 50)

    plot_fft_spectrum(spectrum_signal,min_freq=min_freq,max_freq=max_freq,x_ticks=x_ticks,y_ticks=y_ticks_spectrum,description="Señal FM con $\\Delta_f = 30$Hz y $f_m = 2$Hz",)
    # ------------------------- espectrograma de la señal ------------------------ #
    y_max,y_min=2e3,0
    y_ticks = np.arange(start=y_min, stop=y_max, step=100)
    nperseg = 690
    plot_spectrogram(
        fm_signal,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg *0.95,
        nfft=nperseg*25,
        y_ticks=y_ticks,
        y_min=y_min,
        y_lim=y_max,
        x_lim=50e-3,
        description="Señal FM con $\\Delta_f = 30$Hz y $f_m = 100$Hz",
        v_max=-22,
        v_min=-36,
    )
    # ---------------------------- escribir en el ,wav --------------------------- #
    data = np.astype(fm_signal[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_30.wav", SAMPLE_RATE, data)

def ej1_2b_delta_f_100():
    m_t = cos(amplitude=1, frequency=100, duration=5)
    fm_signal = generate_fm(carrier_freq=1e3, delta_f=100, signal=m_t)

    # --------------------------- espectro de la señal --------------------------- #

    spectrum_signal = spectrum(fm_signal, len(fm_signal[0]))
    y_ticks_spectrum = np.arange(start=0, stop=1.05, step=0.05)
    min_freq,max_freq =400,1.6e3
    x_ticks = np.arange(min_freq, max_freq, 100)

    plot_fft_spectrum(spectrum_signal,min_freq=min_freq,max_freq=max_freq,x_ticks=x_ticks,y_ticks=y_ticks_spectrum,description="Señal FM con $\\Delta_f = 100$Hz y $f_m = 100$Hz",)

    # ------------------------- espectrograma de la señal ------------------------ #
    y_ticks = np.arange(start=0, stop=2e3, step=100)
    nperseg = 520
    plot_spectrogram(
        fm_signal,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg *0.95 ,
        nfft=nperseg*20,
        y_ticks=y_ticks,
        y_lim=2e3,
        x_lim=50e-3,
        description="Señal FM con $\\Delta_f = 100$Hz y $f_m = 100$Hz",
        v_min=-44,
        v_max=-20
    )
    # ---------------------------- escribir en el ,wav --------------------------- #
    data = np.astype(fm_signal[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_100.wav", SAMPLE_RATE, data)

def ej1_2b_delta_f_600():
    m_t = cos(amplitude=1, frequency=100, duration=5)
    fm_signal = generate_fm(carrier_freq=1e3, delta_f=600, signal=m_t)

    # --------------------------- espectro de la señal --------------------------- #
    spectrum_signal = spectrum(fm_signal, len(fm_signal[0]))
    y_ticks_spectrum = np.arange(start=0, stop=1.05, step=0.05)
    min_freq,max_freq =600,1.4e3
    x_ticks = np.arange(min_freq, max_freq, 100)

    plot_fft_spectrum(spectrum_signal,min_freq=min_freq,max_freq=max_freq,x_ticks=x_ticks,y_ticks=y_ticks_spectrum,description="Señal FM con $\\Delta_f = 600$Hz y $f_m = 100$Hz",)
    # ------------------------- espectrograma de la señal ------------------------ #
    y_ticks = np.arange(start=0, stop=2e3, step=500)
    nperseg = 420
    plot_spectrogram(
        fm_signal,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg *0.98,
        nfft=nperseg*25,
        y_ticks=y_ticks,
        y_lim=2e3,
        x_lim=50e-3,
        description="Señal FM con $\\Delta_f = 600$Hz y $f_m = 100$Hz",
        v_min=-44,
        v_max=-26
    )
    # ---------------------------- escribir en el ,wav --------------------------- #
    data = np.astype(fm_signal[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_600.wav", SAMPLE_RATE, data)

def run_ej1_2b():
    # -------------------------- punto 2 fm = 100Hz ------------------------- #
    # ej1_2b_delta_f_30()
    ej1_2b_delta_f_100()
    # ej1_2b_delta_f_600()