import matplotlib.pyplot as plt
import scipy.io.wavfile as wav
from scipy.signal import spectrogram, butter, sosfiltfilt
from utils import cos
import numpy as np


def run_ej4():
# ---------------------------------- audio1 ---------------------------------- #
    sample_rate, data_1 = wav.read(filename="assets/m1.wav")
    time_1 = np.arange(0, len(data_1) / sample_rate, 1 / sample_rate)
    data_normalized = data_1 / (np.max(np.abs(data_1)))
    sgn_1 = (time_1, data_normalized)

# ---------------------------------- audio 2 --------------------------------- #
    sample_rate, data_2 = wav.read(filename="assets/m2.wav")
    time_2 = np.arange(0, len(data_2) / sample_rate, 1 / sample_rate)
    data_normalized = data_2 / (np.max(np.abs(data_2)))
    sgn_2 = (time_2, data_normalized)

    x1 = cos(1, 8e3, duration=len(data_1) / sample_rate)
    modulated_signal_1 = (sgn_1[0], (1 + 0.8 * sgn_1[1]) * x1[1])

    x2 = cos(1, 12e3, duration=len(data_2) / sample_rate)
    modulated_signal_2 = (sgn_2[0], (1 + 0.8 * sgn_2[1]) * x2[1])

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

    x1 = cos(1, 8e3, duration=len(data_1) / sample_rate)


    v = w*x1[1] 

    sos = butter(N=8, Wn=3500, btype='lowpass', output='sos', fs=sample_rate)
    
    v_filtrada = sosfiltfilt(sos, v)
    
    m_recuperada = v_filtrada - np.mean(v_filtrada)
    data1 = np.astype(0.5 * m_recuperada, np.float32)
    wav.write("assets/ej4_señal1_recuperada_v1.wav", sample_rate, data1)


    x2 = cos(1, 12e3, duration=len(data_2) / sample_rate)


    v = w*x2[1] 

    sos = butter(N=8, Wn=3500, btype='lowpass', output='sos', fs=sample_rate)
    
    v_filtrada = sosfiltfilt(sos, v)
    
    m_recuperada = v_filtrada - np.mean(v_filtrada)
    data1 = np.astype(0.5 * m_recuperada, np.float32)
    wav.write("assets/ej4_señal2_recuperada_v1.wav", sample_rate, data1)



# ----- vuelo a demodular pero pongo filtro antes de armar la modulacion ----- #
    sos = butter(N=16, Wn=1.9e3, btype='lowpass', output='sos', fs=sample_rate)
    
    sgn1_filtrada =(sgn_1[0], sosfiltfilt(sos, sgn_1[1]))

    sgn2_filtrada =(sgn_2[0], sosfiltfilt(sos, sgn_2[1]))


    x1 = cos(1, 8e3, duration=len(data_1) / sample_rate)
    modulated_signal_1 = (sgn1_filtrada[0], (1 + 0.8 * sgn1_filtrada[1]) * x1[1])

    x2 = cos(1, 12e3, duration=len(data_2) / sample_rate)
    modulated_signal_2 = (sgn2_filtrada[0], (1 + 0.8 * sgn2_filtrada[1]) * x2[1])

    w = 0.25 * (modulated_signal_1[1] + modulated_signal_2[1])

    data1 = np.astype(w, np.float32)
    wav.write("assets/ej4_señales_moduladas_v2.wav", sample_rate, data1)

# ------------------------ recuperacion de las señales ----------------------- #

    x1 = cos(1, 8e3, duration=len(data_1) / sample_rate)


    v = w*x1[1] 

    sos = butter(N=16, Wn=1.9e3, btype='lowpass', output='sos', fs=sample_rate)
    
    v_filtrada = sosfiltfilt(sos, v)
    
    m_recuperada = (v_filtrada - np.mean(v_filtrada))/ max(np.abs(v_filtrada))
    data1 = np.astype(0.5 * m_recuperada, np.float32)
    wav.write("assets/ej4_señal1_recuperada_v2.wav", sample_rate, data1)


    x2 = cos(1, 12e3, duration=len(data_2) / sample_rate)


    v = w*x2[1] 

    sos = butter(N=16, Wn=1.9e3, btype='lowpass', output='sos', fs=sample_rate)
    
    v_filtrada = sosfiltfilt(sos, v)
    
    m_recuperada = (v_filtrada - np.mean(v_filtrada))/ max(np.abs(v_filtrada))
    data1 = np.astype(0.5 * m_recuperada, np.float32)
    wav.write("assets/ej4_señal2_recuperada_v2.wav", sample_rate, data1)