from utils import *
import numpy as np
import matplotlib.pyplot as plt
import scipy.io.wavfile as wav

from ej1_2a import run_ej1_2a
from ej1_2b import run_ej1_2b
from ej1_3 import run_ej1_3






def run_ej1_1():
    # ------------------ punto 1 coseno de 2 segundos en AM y FM ----------------- #
    m_t = cos(amplitude=1, frequency=1, duration=2)

    fm_signal = generate_fm(carrier_freq=20, delta_f=10, signal=m_t)
    am_signal = generate_am(20, carrier_amp=1, signal=m_t, mu_data=0.5)
    signals = [fm_signal, am_signal]
    labels = ["Señal de FM", "Señal AM"]
    y_ticks = np.arange(-1.5, 2, 0.5)
    plot_signals_w_mt(signals,m_t,1,2,labels=labels,y_ticks=y_ticks)

    





def run_ej1():
    run_ej1_1()
    run_ej1_2a()
    run_ej1_2b()
    run_ej1_3()
