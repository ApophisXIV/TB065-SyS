import matplotlib.pyplot as plt
import scipy.io.wavfile as wav
from scipy.signal import spectrogram, butter, sosfiltfilt
from utils import cos
import numpy as np


def run_ej3():

    sample_rate, data = wav.read(filename="assets/sys_2c_2026.wav")
    time = np.arange(0, len(data) / sample_rate, 1 / sample_rate)
    data_normalized = data / (np.max(np.abs(data)))
    signal = (time, data_normalized)


    x1 = cos(1, 8e3, duration=len(data) / sample_rate)
    modulated_signal = (signal[0], (1 + 0.8 * signal[1]) * x1[1])


    v = modulated_signal[1]*x1[1] 

    f, t, Sxx = spectrogram(
        v, sample_rate, window="hann", nperseg=3840, noverlap=1920
    )
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.ylim(top=35e3)
    plt.title("Señal de audio 1 demodulada con ventana de 40ms")
    plt.colorbar(label="Intensidad [dB]")
    plt.show()

# ------------------------ escritura de v(t) en un.wav ----------------------- #
    data1 = np.astype(0.5 * modulated_signal[1], np.float32)
    wav.write("assets/señal_v_t.wav", sample_rate, data1)

# ------------------- demodulacion y obtener señal original ------------------- #

    sos = butter(N=5, Wn=5e3, btype='lowpass', output='sos', fs=sample_rate)
    
    v_filtrada = sosfiltfilt(sos, v)
    
    m_recuperada = v_filtrada - np.mean(v_filtrada)
    data1 = np.astype(0.5 * m_recuperada, np.float32)
    wav.write("assets/ej3_señal_recuperada.wav", sample_rate, data1)

# -------- comparacion en el tiempo señal original y señal recuperada -------- #

    plt.plot(*signal, label="Señal de audio original", color="#00FF40")
    plt.plot(signal[0], m_recuperada, label = "Señal de audio recuperada", color="#0000FF")
    plt.ylabel("Amplitud")
    plt.xlabel("Tiempo [s]")
    plt.yticks([0.25*i for i in range(-5,5)])
    plt.legend(loc="upper right", facecolor="white", edgecolor="black", framealpha=1)
    plt.show()


# ----------------------- espectrograma señal original ----------------------- #

# señal m(t) original con mi voz antes de todo el sistema
    f, t, Sxx = spectrogram(
        signal[1], sample_rate, window="hann", nperseg=3840, noverlap=1920
    )
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    f, t, Sxx = spectrogram(
        v, sample_rate, window="hann", nperseg=3840, noverlap=1920
    )
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.ylim(top=35e3)
    plt.title("Señal de audio 1 demodulada con ventana de 40ms")
    plt.colorbar(label="Intensidad [dB]")
    plt.ylim(top=25e3)
    plt.title("Señal de audio 1 original con ventana de 40ms")
    plt.colorbar(label="Intensidad [dB]")
    plt.show()




# ----------------------- espectrograma señal recuperada con phi = 0 ----------------------- #
    print(f"valor_maximo_absoluto de la señal recuperada con phi = 0: {max(np.abs(m_recuperada))}")

#aa señal hat(m)(t) a la salida de todo el sistema "m prima de t"
    f, t, Sxx = spectrogram(
        m_recuperada, sample_rate, window="hann", nperseg=3840, noverlap=1920
    )
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx+1e-6)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.ylim(top=25e3)
    plt.title("Señal de audio 1 recuperada con ventana de 40ms")
    plt.colorbar(label="Intensidad [dB]")
    plt.show()

# --------------------- maximo señal recuperada con phi=60 -------------------- #



    x1 = cos(1, 8e3, duration=len(data) / sample_rate)
    modulated_signal = (signal[0], (1 + 0.8 * signal[1]) * x1[1])


    x2 = cos(1, 8e3, duration=len(data) / sample_rate, phase= np.pi/3)

    v = modulated_signal[1]*x2[1]

    sos = butter(N=5, Wn=5e3, btype='lowpass', output='sos', fs=sample_rate)
    
    v_filtrada = sosfiltfilt(sos, v)
    
    m_recuperada = v_filtrada - np.mean(v_filtrada)

    print(f"valor_maximo_absoluto de la señal recuperada con phi = 60: {max(np.abs(m_recuperada))}")
    f, t, Sxx = spectrogram(
        m_recuperada, sample_rate, window="hann", nperseg=3840, noverlap=1920
    )
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx +1e-6)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.ylim(top=25e3)
    plt.title("Señal de audio 1 recuperada con ventana de 40ms ($\phi = 60^\circ$)")
    plt.colorbar(label="Intensidad [dB]")
    plt.show()


# --------------------- maximo señal recuperada con phi=90 -------------------- #



    x1 = cos(1, 8e3, duration=len(data) / sample_rate)
    modulated_signal = (signal[0], (1 + 0.8 * signal[1]) * x1[1])


    x2 = cos(1, 8e3, duration=len(data) / sample_rate, phase= np.pi/2)

    v = modulated_signal[1]*x2[1]

    sos = butter(N=5, Wn=5e3, btype='lowpass', output='sos', fs=sample_rate)
    
    v_filtrada = sosfiltfilt(sos, v)
    
    m_recuperada = v_filtrada - np.mean(v_filtrada)

    print(f"valor_maximo_absoluto de la señal recuperada con phi = 90: {max(np.abs(m_recuperada))}")
    f, t, Sxx = spectrogram(
        m_recuperada, sample_rate, window="hann", nperseg=3840, noverlap=1920
    )
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx +1e-6)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.ylim(top=25e3)
    plt.title("Señal de audio 1 recuperada con ventana de 40ms ($\phi = 90^\circ$)")
    plt.colorbar(label="Intensidad [dB]")
    plt.show()