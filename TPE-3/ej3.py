import numpy as np
from utils import generate_fm, plot_spectrogram, plot_fft_spectrum, plot_signal,cos
import matplotlib.pyplot as plt
import scipy.io.wavfile as wav
from scipy.signal import spectrogram, butter, sosfiltfilt


def demodulation_fm(signal_fm, delta_f,cut_frecuency, sample_rate):
    signal_fm_derivative = (signal_fm[0], np.gradient(signal_fm[1], signal_fm[0]))

    signal_fm_squared_derivative = (signal_fm_derivative[0], np.power(signal_fm_derivative[1],2))

    sos = butter(N=8, Wn=cut_frecuency, btype='lowpass', output='sos', fs=sample_rate)
        
    signal_filtered_lpf = (signal_fm_derivative[0],sosfiltfilt(sos,signal_fm_squared_derivative[1] ))

    signal_filtered_lpf_sqrt = (signal_filtered_lpf[0], np.sqrt(signal_filtered_lpf[1]))

    signal_recovered = (signal_filtered_lpf_sqrt[0], signal_filtered_lpf_sqrt[1]- np.mean(signal_filtered_lpf_sqrt[1]))

    signal_demodulated = (signal_recovered[0],signal_recovered[1]/(2 * np.pi * 5e3))

    return signal_fm_derivative,signal_fm_squared_derivative,signal_filtered_lpf, signal_filtered_lpf_sqrt,signal_demodulated


def demodulation_am(signal_am,carrier_freq,carrier_phase,cut_frecuency, sample_rate):
    x1 = cos(1, carrier_freq, duration=len(signal_am[0]) / sample_rate, phase=carrier_phase)
    mixed_signal = signal_am[1]*x1[1]

    sos = butter(N=5, Wn=5e3, btype='lowpass', output='sos', fs=sample_rate)
    filtered_signal = sosfiltfilt(sos, mixed_signal)
    signal_demodulated = filtered_signal - np.mean(filtered_signal)

    return signal_demodulated

def add_noise(signal, snr):
    noise_amplitude = np.max(signal[1])/snr
    noise = np.random.uniform(-noise_amplitude, noise_amplitude, len(signal[0]))
    signal_noise =signal[1] + noise
    return signal[0], signal_noise



def run_ej3():
    sample_rate, data = wav.read(filename="assets/sys_2c_2026.wav")
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    data_normalized = data / (np.max(np.abs(data)))
    signal = (time, data_normalized)

    delta_f = 5e3 * np.max(signal[1])
    signal_fm = generate_fm(12e3, delta_f=delta_f, signal=signal)
    signal_fm_derivative,signal_fm_squared_derivative,signal_filtered_lpf, signal_filtered_lpf_sqrt,signal_demodulated = demodulation_fm(signal_fm= signal_fm,delta_f= delta_f,cut_frecuency=6e3,sample_rate=sample_rate)

    # -------------------- espectrograma de la señal modulada -------------------- #
    y_ticks = np.arange(0,20e3,2e3)
    nperseg = 2048
    # plot_spectrogram(signal_fm_derivative, sample_rate,nperseg=nperseg,noverlap=nperseg//2,y_ticks=y_ticks, y_lim=20e3, description="Derivada de la señal modulada")

# ------------- graficos del cuadrado de la deriavada de la señal ------------ #
#TODO preguntar sobre normalizar la señal para plotearla
    signal_fm_squared_derivative_normalized=(signal_fm_squared_derivative[0],signal_fm_squared_derivative[1]/np.max(signal_fm_squared_derivative[1]))
    # plot_signal(signal_fm_squared_derivative_normalized, label= "Cuadrado de la derivada de la señal modulada")

    y_ticks = np.arange(0,40e3,2e3)
    nperseg = 2048
    # plot_spectrogram(signal_fm_squared_derivative, sample_rate,nperseg=nperseg,noverlap=nperseg//2,offset_sxx=1e-7,y_ticks=y_ticks, description="Cuadrado de la derivada de la señal modulada")

    # wav.write("assets/ej3_señal_demodulada.wav", sample_rate, data)

# -------- gráficos de las señales durante el rpoceso de demodulación -------- #

    # plot_signal(signal_fm_derivative,x_min=1, x_max=1.0015)
    # plot_signal(signal_fm_squared_derivative,x_min=1, x_max=1.0015 )
    # plot_signal(signal_filtered_lpf,x_min=1, x_max=1.0015)
    # plot_signal(signal_demodulated,x_min=1, x_max=1.0015)

    # ------------------------ señal con ruido con snr 0.1 ----------------------- #
    signal_noise = add_noise(signal_fm,1.1)
    _, axes = plt.subplots(2,1)
    axes[0].plot(*signal_noise, label= "Señal con ruido de snr 0.3")
    axes[1].plot(*signal_fm, label="Señal de fm sin ruido")
    axes[0].legend()
    axes[1].legend()
    plt.show()
    # plot_signal(signal_noise,x_min=1, x_max=1.0015)











































































































































#     delta_f = 5e3 * np.max(signal[1])
#     signal_fm = generate_fm(12e3, delta_f=delta_f, signal=signal)

#     signal_fm_derivative = (signal_fm[0], np.gradient(signal_fm[1], signal_fm[0]))

#     y_ticks = np.arange(0,20e3,2e3)
#     nperseg = 2048
#     # plot_spectrogram(signal_fm_derivative, sample_rate,nperseg=nperseg,noverlap=nperseg//2,y_ticks=y_ticks, y_lim=20e3, description="Derivada de la señal modulada")


# #TODO preguntar sobre normalizar la señal para plotearla

#     signal_fm_squared_derivative = (signal_fm_derivative[0], np.power(signal_fm_derivative[1],2))

#     plt.plot(signal_fm_squared_derivative[0],signal_fm_squared_derivative[1]/np.max(signal_fm_squared_derivative[1]),label= "Cuadrado de la derivada de la señal modulada")
#     plt.legend(loc='upper right', facecolor='white', edgecolor='black', framealpha=1)
#     plt.tight_layout()
#     plt.show()

#     y_ticks = np.arange(0,40e3,2e3)
#     nperseg = 2048
#     plot_spectrogram(signal_fm_squared_derivative, sample_rate,nperseg=nperseg,noverlap=nperseg//2,offset_sxx=1e-7,y_ticks=y_ticks, description="Cuadrado de la derivada de la señal modulada")
    

#     sos = butter(N=8, Wn=6e3, btype='lowpass', output='sos', fs=sample_rate)
        
#     signal_filtered = (signal_fm_derivative[0],sosfiltfilt(sos,signal_fm_squared_derivative[1] ))

#     signal_filtered_sqrt = (signal_filtered[0], np.sqrt(signal_filtered[1]))

#     signal_recovered = (signal_filtered_sqrt[0], signal_filtered_sqrt[1]- np.mean(signal_filtered_sqrt[1]))

#     signal_demodulated = (signal_recovered[0],signal_recovered[1]/(2 * np.pi * 5e3))

#     data = np.astype(signal_demodulated[1], np.float32)
#     wav.write("assets/ej3_señal_demodulada.wav", sample_rate, data)




