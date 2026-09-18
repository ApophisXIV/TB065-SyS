import matplotlib.pyplot as plt
import numpy as np
import scipy.io.wavfile as wav


def wav_info(path):
    with open(path, "rb") as f:
        chunk_id = f.read(4)
        chunk_size = int.from_bytes(f.read(4), "little")
        wav_format = f.read(4)
        subchunk1_id = f.read(4)
        subchunk1_size = int.from_bytes(f.read(4), "little")
        audio_format = int.from_bytes(f.read(2), "little")
        num_channels = int.from_bytes(f.read(2), "little")
        sample_rate = int.from_bytes(f.read(4), "little")
        byte_rate = int.from_bytes(f.read(4), "little")
        block_align = int.from_bytes(f.read(2), "little")
        bits_per_sample = int.from_bytes(f.read(2), "little")
        subchunk2_id = f.read(4)
        subchunk2_size = int.from_bytes(f.read(4), "little")

    print(f"======= Metadata de {path} =======")
    print(f"chunk ID: {chunk_id}")
    print(f"chunk Size: {chunk_size}")
    print(f"format: {wav_format}")
    print(f"subchunk1 ID: {subchunk1_id}")
    print(f"subchunk1 Size: {subchunk1_size}")
    print(f"audio Format: {audio_format}")
    print(f"number of Channels: {num_channels}")
    print(f"sample Rate: {sample_rate}")
    print(f"byte Rate: {byte_rate}")
    print(f"block Align: {block_align}")
    print(f"bits per Sample: {bits_per_sample}")
    print(f"subchunk2 ID: {subchunk2_id}")
    print(f"subchunk2 Size (data size): {subchunk2_size}")
    print(40 * "-")


def run_ej3():
    wav_info("assets/cancion_grabada.wav")
    sample_rate, data = wav.read("assets/cancion_grabada.wav")
    duration_seg = len(data) / sample_rate
    t = np.linspace(0, duration_seg, len(data))

    print(f"samples: {len(data)}")
    print(f"duration seg: {duration_seg:.2f}")

    window_50ms = np.where(t <= 0.05)[0]
    window_500ms = np.where(t <= 0.5)[0]

    signals = [(t[window_50ms], data[window_50ms]), (t[window_500ms], data[window_500ms])]
    labels = ["Tramo 50ms", "Tramo 500ms"]
    colors = ['r', 'g']

    _, axs = plt.subplots(2, 1, figsize=(10, 8))
    for (sgn, label, ax, c) in zip(signals, labels, axs, colors):
        ax.plot(*sgn, color=c, label=label)
        ax.set_ylabel("Amplitud")
        ax.set_xlabel("Tiempo [s]")
        ax.grid(True, which='both', linestyle='--', linewidth=0.5)
        ax.legend(loc='upper right', facecolor='white', edgecolor='black', framealpha=1)

    plt.tight_layout()
    plt.show()
