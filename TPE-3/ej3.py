import numpy as np
from utils import *
import scipy.io.wavfile as wav






def add_noise(signal, snr_db):

    signal_power = np.mean(np.abs(signal[1]) ** 2)
    snr_linear = 10 ** (snr_db / 10)
    noise_power = signal_power / snr_linear
    noise_std = np.sqrt(noise_power)

    noise = np.random.normal(loc=0.0, scale=noise_std, size=signal[1].shape)
    return signal[0], signal[1] + noise


def run_ej3():
    sample_rate, data = wav.read(filename="assets/sys_2c_2026.wav")
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    data_normalized = data / (np.max(np.abs(data)))
    signal = (time, data_normalized)

    k_f = 5e3
    delta_f = k_f * np.max(signal[1])
    fm_signal = generate_fm(12e3, delta_f=delta_f, signal=signal)
    u_t, c_t, e_t, q_t, m_hat = demodulation_fm(fm_signal=fm_signal, k_f=k_f, cut_freq=6e3, sample_rate=sample_rate)

    # -------------------- espectrograma de la señal modulada -------------------- #
    y_max= 30e3
    y_ticks = np.arange(0, y_max, 2e3)
    nperseg = 4096
    plot_spectrogram(u_t, sample_rate,nperseg=nperseg,noverlap=nperseg*0.95,y_ticks=y_ticks, y_lim=y_max, description="Derivada de la señal modulada",v_min=-30)

    # ------------- graficos del cuadrado de la deriavada de la señal ------------ #
    # TODO preguntar sobre normalizar la señal para plotearla
    c_t__normalized = (c_t[0], c_t[1] / np.max(c_t[1]))
    plot_signal(c_t__normalized, label= "Cuadrado de la derivada de la señal modulada")
    y_min, y_max = 18e3,30e3
    y_ticks = np.arange(y_min, y_max, 2e3)
    nperseg = 2048
    plot_spectrogram(c_t__normalized, sample_rate,nperseg=nperseg,noverlap=nperseg*0.7,y_min=y_min,y_lim=y_max,y_ticks=y_ticks, description="Cuadrado de la derivada de la señal modulada",v_min=-50)
    data = np.astype(m_hat[1], np.float32)
    wav.write("assets/ej3_señal_demodulada.wav", sample_rate, data)
# ----------------------- comparacionn hat(m(t)) y m(t) ---------------------- #

    plot_signal_w_mt(signal=m_hat,m_t=signal,x_min=1,x_max=1.0015,label="Señal demodulada")
    nperseg = 4096
    y_min, y_max = 0,10e3
    y_ticks = np.arange(y_min, y_max, 1e3)
    plot_spectrogram(signal, sample_rate,nperseg=nperseg,noverlap=nperseg*0.7,y_lim=y_max,y_ticks=y_ticks, description="Espectrograma de la señal $m(t)$",v_min=-80)

    nperseg = 4096
    y_min, y_max = 0,8e3
    y_ticks = np.arange(y_min, y_max, 1e3)
    plot_spectrogram(m_hat, sample_rate,nperseg=nperseg,noverlap=nperseg*0.7,y_lim=y_max,y_ticks=y_ticks, description="Espectrograma de la señal $m(t)$",v_min=-80)
    


    # -------- graficos de las señales durante el proceso de demodulacion -------- #
    signals = [u_t,c_t,e_t,m_hat]
    labels=["Derivada de la señal fm","Cuadrado de la señal deriavada","Salida del pasabajos","Señal demodulada"]
    for signal,label in zip(signals,labels):
        plot_signal(signal,x_min=1, x_max=1.0015,label=label)

    # ------------------------- demodulaciones con ruido ------------------------- #
    am_signal = generate_am(8e3, 1, signal, 0.8, sample_rate)
    snr_values = [10, 25, 50]
    for snr in snr_values:
        fm_signal_noise = add_noise(fm_signal, snr)
        _, _, _, _, fm_m_hat = demodulation_fm(fm_signal_noise, k_f, 6e3, sample_rate)
        data = np.astype(fm_m_hat[1], np.float32)
        wav.write(f"assets/ej3_señal_fm_snr_{snr}dB_sin_normalizar.wav", SAMPLE_RATE, data)

        _, _, _, _, fm_m_hat_normalized = demodulation_fm(
                fm_signal_noise, k_f, 6e3, sample_rate, is_normalized=True
            )
        data = np.astype(fm_m_hat_normalized[1], np.float32)
        wav.write(f"assets/ej3_señal_fm_snr_{snr}dB_normalizado.wav", SAMPLE_RATE, data)

        am_signal_noise = add_noise(am_signal,snr)
        am_m_hat = demodulation_am(am_signal_noise, 8e3, 0, 4e3, sample_rate)
        data = np.astype(am_m_hat[1], np.float32)
        wav.write(f"assets/ej3_señal_am_snr_{snr}dB.wav", SAMPLE_RATE, data)

    snr_values = [10, 25, 50]
    for snr in snr_values:
        salida_preenfasis = filter_preenfasis(signal,0.9)
        fm_signal= generate_fm(12e3, delta_f=delta_f, signal=salida_preenfasis)
        fm_signal_noise = add_noise(fm_signal, snr)
        _, _, _, _, fm_m_hat = demodulation_fm(salida_preenfasis, k_f, 6e3, sample_rate)
        m_hat_deenfasis= filter_deenfasis(fm_m_hat,0.9)
        data = np.astype(m_hat_deenfasis[1], np.float32)
        wav.write(f"assets/ej3_señal_fm_snr_{snr}dB_sin_normalizar_con_preenfasis_y_deenfasis.wav", SAMPLE_RATE, data)

        _, _, _, _, fm_m_hat_normalized = demodulation_fm(
                fm_signal_noise, k_f, 6e3, sample_rate, is_normalized=True
            )
        m_hat_deenfasis= filter_deenfasis(fm_m_hat_normalized,0.9)
        data = np.astype(m_hat_deenfasis[1], np.float32)
        wav.write(f"assets/ej3_señal_fm_snr_{snr}dB_normalizado_con_preenfasis_y_deenfasis.wav", SAMPLE_RATE, data)






