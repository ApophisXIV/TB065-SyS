import scipy.io.wavfile as wav
from utils import cos

# TODO: Consultar si la idea es ver aliasing al samplear a 1k
# como veniamos trabajando en los ejercicios anteriores o
# lo tenemos que subir para que samplee correctamente sin aliasing
SAMPLE_RATE_2K = 2000


def run_ej4():
    x1 = cos(1, 440, sample_rate=SAMPLE_RATE_2K, duration=3)
    x2 = cos(1, 880, sample_rate=SAMPLE_RATE_2K, duration=3)

    wav.write("assets/audio_cos_440.wav", SAMPLE_RATE_2K, x1[1])
    wav.write("assets/audio_cos_880.wav", SAMPLE_RATE_2K, x2[1])
