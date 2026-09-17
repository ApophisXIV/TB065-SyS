import numpy as np

SAMPLE_RATE = 1000
DURATION = 1.0
PI = np.pi


def cos(amplitude, frequency, phase=0.0, duration=DURATION, sample_rate=SAMPLE_RATE):
    t = np.arange(0, duration, 1 / sample_rate)
    x = amplitude * np.cos(2 * np.pi * frequency * t + phase)
    return t, x
