import numpy as np
from scipy.integrate import cumulative_trapezoid as integrate_signal
from scipy.signal import spectrogram, butter, sosfiltfilt
from scipy.signal import lfilter,freqz
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


SAMPLE_RATE = 96000
DURATION = 1.0
PI = np.pi


def cos(amplitude, frequency, phase=0.0, duration=DURATION, sample_rate=SAMPLE_RATE):
    t = np.arange(0, duration, 1 / sample_rate)
    x = amplitude * np.cos(2 * np.pi * frequency * t + phase)
    return t, x


def spectrum(signal, n_points, is_normalized=True):
    data_fft = np.fft.fft(signal[1], n=n_points)
    if is_normalized:
        data_fft = data_fft / max(np.abs(data_fft))
    freqs = np.fft.fftfreq(n_points, 1 / SAMPLE_RATE)
    return freqs, data_fft


def cut_signal(signal, max=None, min=0):
    if max is None:
        mask = signal[0] >= min
    else:
        mask = (signal[0] <= max) & (signal[0] >= min)
    return signal[0][np.where(mask)], signal[1][np.where(mask)]


def plot_signal(signal, x_min=0, x_max=None, label=None):
    signal = cut_signal(signal,min=x_min,max=x_max)
    
    plt.plot(*signal, label=label, color="b")
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Amplitud")
    if label is not None:
        plt.legend(
            loc="upper right", facecolor="white", edgecolor="black", framealpha=1
        )
    plt.tight_layout()
    plt.show()

def plot_signal_w_mt(signal,m_t, y_ticks = None, label=None,x_min=0,x_max=None):
    signal = cut_signal(signal,min=x_min,max=x_max)
    m_t = cut_signal(m_t,min=x_min,max=x_max)
    plt.plot(*signal, label=label, lw=0.75,c="b")
    plt.plot(*m_t,label="Señal modulante",ls="--", c="r")
    plt.yticks(y_ticks)
    plt.ylabel("Amplitud")
    plt.xlabel("Tiempo [s]")
    if label is not None:
        plt.legend(
            loc="upper right", facecolor="white", edgecolor="black", framealpha=1
        )
    plt.tight_layout(pad=0.2)
    plt.show()

def plot_signals_w_mt(signals,m_t, ncols, nrows, y_ticks = None, labels=None,x_min=0,x_max=None):
    fig, axes = plt.subplots(nrows, ncols, layout="constrained")
    for ax, signal, label in zip(axes, signals, labels):
        signal = cut_signal(signal,min=x_min,max=x_max)
        ax.plot(*signal, label=label, lw=0.75,c="b")
        ax.plot(*m_t,label="Señal modulante",ls="--", c="m")
        ax.set_yticks(y_ticks)
        ax.set_ylabel("Amplitud")
        ax.set_xlabel("Tiempo [s]")
        if label is not None:
            ax.legend(
                loc="upper right", facecolor="white", edgecolor="black", framealpha=1
            )
    fig.tight_layout(pad=0.2)
    plt.show()


def plot_fft_spectrum(
    spectrum,
    max_freq,
    min_freq=0,
    x_ticks=None,
    y_ticks=None,
    description=None,
    minor_locator=20,
    is_db=False,
    width=1,
):

    freq = spectrum[0][np.where((spectrum[0] > 0) & (spectrum[0] < max_freq))]
    magnitude = np.abs(
        spectrum[1][np.where((spectrum[0] > 0) & (spectrum[0] < max_freq))]
    )

    # magnitude = 10*np.log10(magnitude)
    _, ax = plt.subplots()
    if is_db:
        ax.set_yscale("log")
    markerline, stemlines, _ = ax.stem(
        freq, magnitude, linefmt="b-", markerfmt="bo", basefmt="r-", label=description
    )
    markerline.set_markersize(width)
    stemlines.set_linewidth(width)
    ax.set_ylabel("Amplitud")
    ax.set_xlabel("Frecuencia [Hz]")
    ax.set_xlim(xmin=min_freq, xmax=max_freq)

    if x_ticks is not None:
        ax.set_xticks(x_ticks)
        ax.ticklabel_format()
    else:
        ax.xaxis.set_minor_locator(MultipleLocator(minor_locator))
    if y_ticks is not None:
        ax.set_yticks(y_ticks)
    ax.tick_params(axis="both", which="major", length=6)
    ax.grid(True, which="both", linestyle="--", linewidth=0.5)
    ax.legend(loc="upper right", facecolor="white", edgecolor="black", framealpha=1)

    plt.tight_layout()
    plt.show()


def plot_spectrogram(
    signal,
    sample_rate,
    nperseg=None,
    noverlap=None,
    y_min=0,
    x_lim=None,
    v_min=None,
    v_max=None,
    y_lim=None,
    y_ticks=None,
    nfft=None,
    description=None,
):
    signal = cut_signal(signal, x_lim)
    f, t, Sxx = spectrogram(
        signal[1],
        sample_rate,
        window="hann",
        detrend=False,
        nperseg=nperseg,
        noverlap=noverlap,
        nfft=nfft,
    )
    # Sxx = Sxx / np.max(Sxx.flatten())
    Sxx = 10.0 * np.log10(Sxx)
    plt.pcolormesh(t, f, Sxx, cmap="jet", vmin=v_min, vmax=v_max)
    plt.ylabel("Frecuencia [Hz]")
    plt.xlabel("Tiempo [s]")
    plt.grid(linestyle="--", linewidth=0.5, color="white")
    if y_lim is not None:
        plt.ylim(bottom=y_min, top=y_lim)
    if y_ticks is not None:
        plt.yticks(y_ticks)
    if description is not None:
        plt.title(description)

    plt.colorbar(label="Intensidad [dB]")
    plt.show()

def preenfasis(alpha):
    fs = SAMPLE_RATE
    b = [1, -alpha]
    a = [1, 0]
    f,H =freqz(b,a,fs=fs)
    return (a,b,f,H)

def filter_preenfasis(signal,alpha=0.9):
    a,b,_,_ = preenfasis(alpha)
    sgn = lfilter(b,a,signal[1])
    return (signal[0],sgn)

def deenfasis(alpha):
    fs = SAMPLE_RATE
    b = [1, 0]
    a = [1, -alpha]
    f,H =freqz(b,a,fs=fs)
    return (a,b,f,H)

def filter_deenfasis(signal,alpha=0.9):
    a,b,_,_ = deenfasis(alpha)
    sgn = lfilter(b,a,signal[1])
    return (signal[0],sgn)

def derivator():
    fs = SAMPLE_RATE
    b=[fs,-fs]
    a=[1,0]
    f,H =freqz(b,a,fs=fs)
    return (a,b,f,H)

def signal_derivator(signal):
    a,b,_,_ = derivator()
    sgn = lfilter(b,a,signal[1])
    return (signal[0],sgn)


def signal_pow_2(signal):
    return signal[0], np.power(signal[1], 2)


def signal_sqrt(signal):
    return signal[0], np.sqrt(np.maximum(signal[1], 0.0))


def low_pass_filter(signal, cut_freq, sample_rate):
    sos = butter(N=4, Wn=cut_freq, btype="lowpass", output="sos", fs=sample_rate)
    return signal[0], sosfiltfilt(sos, signal[1])


def divide_signals(sgn1, sgn2):
    return (sgn1[0], sgn1[1] / np.maximum(abs(sgn2[1]), 0.1))


def signal_multiplier(sgn1, sgn2):
    return sgn1[0], sgn1[1] * sgn2[1]


def remove_dc(signal):
    return signal[0], signal[1] - np.mean(signal[1])


def amplitude_adj(signal, factor):
    return signal[0], signal[1] * factor


"""
               +---+   v(t)   +-----------+    +----------------+
s(t) --------->| x |--------->| Pasabajos |--> | restar coninua |--> m_hat(t)
               +---+          +-----------+    +----------------+
                 ^
                 |                   
         cos(2*pi*fc*t)
"""


def demodulation_am(am_signal, carrier_freq, carrier_phase, cut_freq, sample_rate):
    x1 = cos(
        1, carrier_freq, duration=len(am_signal[0]) / sample_rate, phase=carrier_phase
    )
    v_t = signal_multiplier(am_signal, x1)
    v_filtered = low_pass_filter(v_t, cut_freq, sample_rate)
    m_hat = remove_dc(v_filtered)
    return m_hat


def generate_am(
    carrier_freq,
    carrier_amp,
    signal,
    mu_data,
    sample_rate=SAMPLE_RATE,
    carrier_phase=0,
    is_supressed_carier=False,
):
    x1 = cos(
        carrier_amp, carrier_freq, carrier_phase, duration=len(signal[1]) / sample_rate
    )
    if is_supressed_carier:
        return (signal[0], mu_data * signal[1] * x1[1])
    else:
        return signal[0], (1 + mu_data * signal[1]) * x1[1]


def generate_fm(carrier_freq, delta_f, signal):
    k_f = delta_f / max(np.abs(signal[1]))
    integrated_signal = integrate_signal(signal[1], signal[0], initial=0)
    signal_fm = np.cos(
        2 * np.pi * carrier_freq * signal[0] + 2 * np.pi * k_f * integrated_signal
    )
    return signal[0], signal_fm


""" señal normalizada -> usar cuando hay ruido
          +-----------+ u(t) +--------------+   y1(t)
       +->| Derivador |----->| Detector de  |------+
       |  +-----------+      |  envolvente  |      |
       |                     +--------------+      v    q(t)  +-----------------+ 
s(t) --+                                         [ / ]------->| Restar continua |--> m_hat(t)
       |                                           ^          |    y escalar    |
       |                     +--------------+      |          +-----------------+
       +-------------------->| Detector de  |------+          
                             |  envolvente  |    y2(t)
                             +--------------+   
"""


""" con la señal sin normalizar y sin ruido
          +-----------+ u(t) +-----------+  c(t) +-----------+  e(t) +-------+ y1(t) +-----------------+
s(t) --->| Derivador  |----->| Elevar al |------>| Pasabajos |------>| Raiz  |---->  | Restar continua |--> m_hat(t)
          +-----------+      |  cuadrado |       +-----------+       +-------+       | y escalar       |
                             +-----------+                                           +-----------------+
                           
                        |--------------------------------------------------------|
                                            Envelope detector
"""


def envelope_detector(fm_signal, cut_freq, sample_rate):
    c_t = signal_pow_2(fm_signal)
    e_t = low_pass_filter(c_t, cut_freq, sample_rate)
    a = amplitude_adj(e_t, np.sqrt(2))
    y1_t = signal_sqrt(a)
    return c_t, e_t, y1_t


def demodulation_fm(fm_signal, k_f, cut_freq, sample_rate, is_normalized=False):
    u_t = signal_derivator(fm_signal)

    c_t, e_t, y1_t = envelope_detector(u_t, cut_freq, sample_rate)
    if is_normalized:
        _, _, y2_t = envelope_detector(fm_signal, cut_freq, sample_rate)
        q_t = divide_signals(y1_t, y2_t)
    else:
        q_t = y1_t

    signal_without_dc = remove_dc(q_t)
    m_hat = amplitude_adj(signal_without_dc, 1 / (2 * np.pi * k_f))

    return u_t, c_t, e_t, q_t, m_hat
