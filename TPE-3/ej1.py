from utils import cos, spectrum, generate_am, generate_fm, plot_spectrogram,SAMPLE_RATE,plot_fft_spectrum
import numpy as np
import matplotlib.pyplot as plt
import scipy.io.wavfile as wav

# from scipy.integrate import cumulative_trapezoid as integrate_signal


def run_ej1_1():
    # ------------------ punto 1 coseno de 2 segundos en AM y FM ----------------- #
    m_t = cos(amplitude=1, frequency=1, duration=2)

    signal_fm = generate_fm(carrier_freq=20, delta_f=10, signal=m_t)

    signal_am = generate_am(20, carrier_amp=1, signal=m_t, mu_data=0.5)

    _, ax = plt.subplots(2, 1)

    ax[0].plot(signal_fm[0], signal_fm[1], label="Señal de FM", lw=1)
    ax[1].plot(signal_am[0], signal_am[1], label="Señal AM", linestyle="-", lw=0.75)
    ax[1].set_yticks([0.5 * i for i in range(-3, 4)])
    plt.tight_layout()
    plt.show()


def run_ej1_2a():
    # -------------------------- punto 2 delta_f = 300Hz ------------------------- #

    # --------------------------------- fm = 2Hz --------------------------------- #
    m1_t = cos(amplitude=1, frequency=2, duration=5)
    signal_fm = generate_fm(carrier_freq=1e3, delta_f=300, signal=m1_t)
    spectrum_signal = spectrum(signal_fm, len(signal_fm[0]))
    y_ticks = np.arange(start=0, stop=1.05, step=0.05)
    x_ticks = np.arange(600, 1.4e3, 40)
    plot_fft_spectrum(
        spectrum_signal,
        min_freq=600,
        max_freq=1.4e3,
        x_ticks=x_ticks,
        y_ticks=y_ticks,
        description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 2$Hz",
    )

    nperseg = 2048
    y_ticks = np.arange(start=0, stop=2.5e3, step=500)
    plot_spectrogram(
        signal_fm,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg // 2,
        nfft=4096,
        y_ticks=y_ticks,
        y_lim=2e3,
        description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 2$Hz",
    )
    data = np.astype(signal_fm[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_2Hz_deltaf_300.wav", SAMPLE_RATE, data)

    # -------------------------------- fm = 100Hz -------------------------------- #
    m2_t = cos(amplitude=1, frequency=100, duration=5)
    signal_fm = generate_fm(carrier_freq=1e3, delta_f=300, signal=m2_t)

    spectrum_signal = spectrum(signal_fm, len(signal_fm[0]))
    min_freq, max_freq, step = 280, 1.7e3, 80
    x_ticks = np.arange(min_freq, max_freq + step, step)
    y_ticks = np.arange(start=0, stop=1.05, step=0.05)
    # plot_fft_spectrum(spectrum_signal,min_freq=min_freq, max_freq=max_freq,x_ticks= x_ticks, y_ticks=y_ticks, description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 100$Hz")

    nperseg = 512
    y_ticks = np.arange(start=0, stop=2.5e3, step=500)
    # plot_spectrogram(signal_fm,SAMPLE_RATE, nperseg=nperseg, noverlap= nperseg//2, nfft=nperseg*2,y_ticks=y_ticks, y_lim= 2.5e3 , description ="Señal FM con $\\Delta_f = 300$Hz y $f_m = 100$Hz")
    data = np.astype(signal_fm[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_300.wav", SAMPLE_RATE, data)

    # -------------------------------- fm = 500Hz -------------------------------- #
    m3_t = cos(amplitude=1, frequency=500, duration=5)
    signal_fm = generate_fm(carrier_freq=1e3, delta_f=300, signal=m3_t)

    spectrum_signal = spectrum(signal_fm, len(signal_fm[0]))
    min_freq, max_freq, step = 400, 2.6e3, 200
    x_ticks = np.arange(min_freq, max_freq + step, step)
    y_ticks = np.arange(start=0, stop=1.05, step=0.05)
    # plot_fft_spectrum(spectrum_signal, min_freq=min_freq, max_freq=max_freq,x_ticks= x_ticks, y_ticks=y_ticks, description="Señal FM con $\\Delta_f = 300$Hz y $f_m = 500$Hz")

    nperseg = 512
    y_ticks = np.arange(start=0, stop=2.5e3, step=500)
    # plot_spectrogram(signal_fm,SAMPLE_RATE, nperseg=nperseg, noverlap= nperseg//2, y_ticks=y_ticks, y_lim= 2.5e3 , description ="Señal FM con $\\Delta_f = 300$Hz y $f_m = 500$Hz")
    data = np.astype(signal_fm[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_500Hz_deltaf_300.wav", SAMPLE_RATE, data)


def run_ej1_2b():
    # ---------------------------- punto 2 fm = 100Hz ---------------------------- #

    # ------------------------------ delta_f = 30Hz ------------------------------ #
    m3_t = cos(amplitude=1, frequency=100, duration=5)
    signal_fm = generate_fm(carrier_freq=1e3, delta_f=30, signal=m3_t)

    min_freq, max_freq, step = 600, 1.4e3, 40
    x_ticks = np.arange(min_freq, max_freq + step, step)
    y_ticks = np.arange(start=0, stop=1.05, step=0.05)
    spectrum_signal = spectrum(signal_fm, len(signal_fm[0]))
    plot_fft_spectrum(
        spectrum_signal,
        min_freq=min_freq,
        max_freq=max_freq,
        x_ticks=x_ticks,
        y_ticks=y_ticks,
        description="Señal FM con $\\Delta_f = 30$Hz y $f_m = 100$Hz",
    )

    nperseg = 1024
    y_ticks = np.arange(start=0, stop=2e3, step=500)
    plot_spectrogram(
        signal_fm,
        SAMPLE_RATE,
        nperseg=nperseg,
        noverlap=nperseg // 2,
        nfft=nperseg * 2,
        y_ticks=y_ticks,
        y_lim=2e3,
        description="Señal FM con $\\Delta_f = 30$Hz y $f_m = 100$Hz",
    )

    data = np.astype(signal_fm[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_30.wav", SAMPLE_RATE, data)

    # ------------------------------ delta_f = 100Hz ----------------------------- #
    m3_t = cos(amplitude=1, frequency=100, duration=5)
    signal_fm = generate_fm(carrier_freq=1e3, delta_f=100, signal=m3_t)

    min_freq, max_freq, step = 400, 1.6e3, 100
    x_ticks = np.arange(min_freq, max_freq + step, step)
    y_ticks = np.arange(start=0, stop=1.05, step=0.05)
    spectrum_signal = spectrum(signal_fm, len(signal_fm[0]))
    # plot_fft_spectrum(spectrum_signal,min_freq=min_freq, max_freq=max_freq,x_ticks=x_ticks, y_ticks=y_ticks, description="Señal FM con $\\Delta_f = 100$Hz y $f_m = 100$Hz")

    nperseg = 2048
    y_ticks = np.arange(start=0, stop=2.5e3, step=500)
    # plot_spectrogram(signal_fm,SAMPLE_RATE, nperseg=nperseg, noverlap= nperseg//2, y_ticks=y_ticks, y_lim= 2.5e3, description ="Señal FM con $\\Delta_f = 100$Hz y $f_m = 100$Hz")

    data = np.astype(signal_fm[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_100.wav", SAMPLE_RATE, data)

    # ------------------------------ delta_f = 600Hz ----------------------------- #
    m3_t = cos(amplitude=1, frequency=100, duration=5)
    signal_fm = generate_fm(carrier_freq=1e3, delta_f=30, signal=m3_t)
    spectrum_signal = spectrum(signal_fm, len(signal_fm[0]))

    min_freq, max_freq, step = 600, 1.4e3, 100
    x_ticks = np.arange(min_freq, max_freq + step, step)
    y_ticks = np.arange(start=0, stop=1.05, step=0.05)
    # plot_fft_spectrum(spectrum_signal,min_freq= min_freq, max_freq=max_freq,x_ticks=x_ticks, y_ticks=y_ticks, description="Señal FM con $\\Delta_f = 600$Hz y $f_m = 100$Hz")

    nperseg = 2048
    y_ticks = np.arange(start=0, stop=2.5e3, step=500)
    # plot_spectrogram(signal_fm,SAMPLE_RATE, nperseg=nperseg, noverlap= nperseg//2, y_ticks=y_ticks, y_lim= 2.5e3 , description ="Señal FM con $\\Delta_f = 600$Hz y $f_m = 100$Hz")

    data = np.astype(signal_fm[1], np.float32)
    wav.write("assets/ej1_señal_FM_fm_100Hz_deltaf_600.wav", SAMPLE_RATE, data)


def run_ej1_3():
    sample_rate, data = wav.read(filename="assets/sys_2c_2026.wav")
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    data_normalized = data / (np.max(np.abs(data)))
    signal = (time, data_normalized)
    # --------------------------------- señal AM --------------------------------- #
    signal_am = generate_am(8e3, 1, signal, 0.8, SAMPLE_RATE)
    nperseg = 4096
    # plot_spectrogram(signal=signal_am,sample_rate=sample_rate,nperseg=nperseg,noverlap=nperseg//2,y_min=2e3, y_lim=14e3, offset_sxx=1e-6, description= "Señal de AM" )

    # -------------------------- SEñal FM con k_f = 1kHz ------------------------- #
    delta_f = 1e3 * np.max(signal[1])
    signal_fm = generate_fm(12e3, delta_f=delta_f, signal=signal)
    nperseg = 3400
    # plot_spectrogram(signal=signal_fm,sample_rate=sample_rate,nperseg=nperseg,noverlap=nperseg//2,y_min=7e3, y_lim=17e3,  offset_sxx=1e-6, nfft=nperseg*2, description="Señal de FM con $k_f = 1$kHz ")

    # -------------------------- Señal FM con k_f = 5kHz ------------------------- #
    delta_f = 5e3 * np.max(signal[1])
    signal_fm = generate_fm(12e3, delta_f=delta_f, signal=signal)
    nperseg = 2048
    y_ticks = np.arange(2e3, 22e3, 2e3)
    plot_spectrogram(
        signal=signal_fm,
        sample_rate=sample_rate,
        nperseg=nperseg,
        noverlap=nperseg // 2,
        y_min=2e3,
        y_lim=22e3,
        y_ticks=y_ticks,
        offset_sxx=1e-6,
        nfft=nperseg * 2,
        description="Señal de FM con $k_f = 5$kHz ",
    )


def run_ej1():
    run_ej1_1()
    run_ej1_2a()
    run_ej1_2b()
    run_ej1_3()
