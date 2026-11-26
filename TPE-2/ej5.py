import matplotlib.pyplot as plt
import numpy as np
import scipy.io.wavfile as wav
from utils import cos, spectrum,demodulation_am
from scipy.signal import spectrogram, butter, sosfiltfilt



def run_ej5():
    sample_rate,data = wav.read(filename="assets/emisoras.wav")

    data_sgn = (np.arange(0, len(data) / sample_rate, 1 / sample_rate), data / (np.max(np.abs(data))))
    fft_emisoras = spectrum(data_sgn, n_points= len(data), is_normalized=True)
    # phase
    fft_emisoras_phase = np.angle(fft_emisoras[1])
    plt.plot(fft_emisoras[0], fft_emisoras_phase)
    plt.xlim(-50e3, 50e3)
    plt.title("Fase de emisoras.wav")
    plt.ylabel("Fase [rad]")
    plt.xlabel("Frecuencia [Hz]")
    plt.grid(linestyle='--', linewidth=0.25)
    plt.show()
    print("Fase para (9k, 17k, 26k, 38k) = ", fft_emisoras_phase[[int(9e3*len(data)/sample_rate), int(17e3*len(data)/sample_rate), int(26e3*len(data)/sample_rate), int(38e3*len(data)/sample_rate)]])
    print("Fase en radianes para (9k, 17k, 26k, 38k) notacion ingenieria = ", fft_emisoras_phase[[int(9e3*len(data)/sample_rate), int(17e3*len(data)/sample_rate), int(26e3*len(data)/sample_rate), int(38e3*len(data)/sample_rate)]] * 180/np.pi)


    f, t, Sxx = spectrogram(data, sample_rate,window='hann',nperseg=4096,noverlap=2048)
    Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx + 1e-6)
    plt.pcolormesh(t, f, Sxx, cmap="jet")
    plt.ylabel("Frequency [Hz]")
    plt.xlabel("Time [s]")
    plt.yticks([1e3*i for i in range(48)], fontsize = 12)
    plt.xticks([i for i in range(len(data) // sample_rate)])
    plt.title("Espectrograma de emisoras.wav")
    plt.colorbar(label="Intensity [dB]")
    plt.show()


# --------------------- recuperacion de señales de audio --------------------- #


    carrier_frequencies =[9e3,17e3,26e3,38e3]
    carrier_phases = [0,0.25*np.pi,0.5*np.pi,2.356]
    cut_frecuencies = [4e3,3e3,4e3,4e3]
    emisora_numbers = [1,2,3,4]

    for carrier_freq,carrier_phase,cut_freq,emisora_number in zip(carrier_frequencies,carrier_phases,cut_frecuencies,emisora_numbers):
        m_hat = demodulation_am(data,carrier_freq=carrier_freq, carrier_phase=carrier_phase,cut_freq=cut_freq,n_lpf=8)
        data1 = np.astype(0.5 * m_hat[1], np.float32)
        wav.write(f"assets/ej5_emisora{emisora_number}_recuperada.wav", sample_rate, data1)
        































# # ------------------------------- emisora de 9k ------------------------------ #
   

#     # x1 = cos(1, 9e3, duration=len(data) / sample_rate)
#     # v = data*x1[1] 
#     # sos = butter(N=8, Wn=4e3, btype='lowpass', output='sos', fs=sample_rate)
#     # v_filtrada = sosfiltfilt(sos, v)
#     # m_recuperada = v_filtrada - np.mean(v_filtrada)
#     m_hat = demodulation_am(data,9e3,cut_freq=4e3,n_lpf=8)
#     data1 = np.astype(0.5 * m_hat[1], np.float32)
#     wav.write("assets/ej5_emisora1_recuperada.wav", sample_rate, data1)

# # ------------------------------ emisora de 17k ------------------------------ #

#     x1 = cos(1, 17e3, duration=len(data) / sample_rate,phase=0.25*np.pi)

#     v = data*x1[1] 

#     sos = butter(N=8, Wn=3e3, btype='lowpass', output='sos', fs=sample_rate)
    
#     v_filtrada = sosfiltfilt(sos, v)
    
#     m_recuperada = v_filtrada - np.mean(v_filtrada)
#     data1 = np.astype(0.5 * m_recuperada, np.float32)
#     wav.write("assets/ej5_emisora2_recuperada.wav", sample_rate, data1)


# # ------------------------------ emisora de 26k ------------------------------ #

#     x1 = cos(1, 26e3, duration=len(data) / sample_rate,phase=0.5*np.pi)

#     v = data*x1[1] 

#     sos = butter(N=8, Wn=4e3, btype='lowpass', output='sos', fs=sample_rate)
    
#     v_filtrada = sosfiltfilt(sos, v)
    
#     m_recuperada = v_filtrada - np.mean(v_filtrada)
#     data1 = np.astype(0.5 * m_recuperada, np.float32)
#     wav.write("assets/ej5_emisora3_recuperada.wav", sample_rate, data1)


# # ------------------------------ emisora de 38k ------------------------------ #

#     x1 = cos(1, 38e3, duration=len(data) / sample_rate, phase=2.356)

#     v = data*x1[1] 

#     sos = butter(N=8, Wn=4e3, btype='lowpass', output='sos', fs=sample_rate)
    
#     v_filtrada = sosfiltfilt(sos, v)
    
#     m_recuperada = v_filtrada - np.mean(v_filtrada)
#     data1 = np.astype(0.5 * m_recuperada, np.float32)
#     wav.write("assets/ej5_emisora4_recuperada.wav", sample_rate, data1)




    