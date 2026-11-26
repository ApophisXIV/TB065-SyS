import matplotlib.pyplot as plt
import scipy.io.wavfile as wav
from scipy.signal import spectrogram, butter, sosfiltfilt
from utils import cos,generate_am,demodulation_am,low_pass_filter
import numpy as np


def run_ej4():
# ---------------------------------- audio1 ---------------------------------- #
    sample_rate, data_1 = wav.read(filename="assets/m1.wav")
    time_1 = np.arange(0, len(data_1) / sample_rate, 1 / sample_rate)
    data_normalized = data_1 / (np.max(np.abs(data_1)))
    sgn_1 = (time_1, data_normalized)
    modulated_signal_1 = generate_am(carrier_freq=8e3,carrier_amp=1,carrier_phase=0,signal=sgn_1,mu_data=0.8,sample_rate=sample_rate)

# ---------------------------------- audio 2 --------------------------------- #
    sample_rate, data_2 = wav.read(filename="assets/m2.wav")
    time_2 = np.arange(0, len(data_2) / sample_rate, 1 / sample_rate)
    data_normalized = data_2 / (np.max(np.abs(data_2)))
    sgn_2 = (time_2, data_normalized)
    modulated_signal_2 = generate_am(carrier_freq=12e3,carrier_amp=1,carrier_phase=0,signal=sgn_2,mu_data=0.8,sample_rate=sample_rate)


    w = 0.25 * (modulated_signal_1[1] + modulated_signal_2[1])

# --------------- escritura de las señales moduladas en un .wav -------------- #
    data1 = np.astype(w, np.float32)
    wav.write("assets/ej4_señales_moduladas_v1.wav", sample_rate, data1)

# ------------------------------- espectrograma ------------------------------ #
    f, t, Sxx = spectrogram(
        w, sample_rate, window="hann", nperseg=3840,noverlap=1920
    )

    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx+1e-8)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.grid(linestyle='--', linewidth=0.25)
    plt.ylim(top=36e3)
    plt.yticks([2e3*i for i in range(18)])
    plt.title("Señal de audio 2 y señal de audio 3 moduladas con ventana de 40ms")
    plt.colorbar(label="Intensidad [dB]")
    plt.show()

# ------------------------ recuperacion de las señales ----------------------- #
    carrier_frequencies = [8e3,12e3]

    for i,carrier_freq in enumerate(carrier_frequencies):
        m_hat = demodulation_am(w,carrier_freq,0,3.5e3,sample_rate,n_lpf=8)
        data = np.astype(0.5 * m_hat[1], np.float32)
        wav.write(f"assets/ej4_señal{i}_recuperada_v1.wav", sample_rate, data)


# ----- vuelvo a demodular pero pongo filtro antes de armar la modulacion ----- #
    sgn1_filtrada = low_pass_filter(sgn_1,1.9e3,n=16)
    sgn2_filtrada =low_pass_filter(sgn_2,1.9e3,n=16)

    modulated_signal_1 =   generate_am(carrier_freq=8e3,carrier_amp=1,carrier_phase=0,signal=sgn1_filtrada,mu_data=0.8,sample_rate=sample_rate)

    modulated_signal_2 = generate_am(carrier_freq=12e3,carrier_amp=1,carrier_phase=0,signal=sgn2_filtrada,mu_data=0.8,sample_rate=sample_rate)

    w = 0.25 * (modulated_signal_1[1] + modulated_signal_2[1])

    data = np.astype(w, np.float32)
    wav.write("assets/ej4_señales_moduladas_v2.wav", sample_rate, data)

# ------------------------ recuperacion de las señales ----------------------- #
    carrier_frequencies = [8e3,12e3]
    for i,carrier_freq in enumerate(carrier_frequencies):
        m_hat = demodulation_am(w,carrier_freq,0,3.5e3,sample_rate,n_lpf=8)
        data = np.astype(0.5 * m_hat[1], np.float32)
        wav.write(f"assets/ej4_señal{i}_recuperada_v2.wav", sample_rate, data)
    