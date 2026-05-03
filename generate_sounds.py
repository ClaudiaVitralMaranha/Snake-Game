import numpy as np
import wave
import struct
import os

def generate_tone(filename, freq, duration=0.15, volume=0.5, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    waveform = volume * np.sin(2 * np.pi * freq * t)

    os.makedirs("audio", exist_ok=True)

    filepath = os.path.join("audio", filename)

    with wave.open(filepath, "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)        
        f.setframerate(sample_rate)

        for sample in waveform:
            f.writeframes(struct.pack('<h', int(sample * 32767)))

    print(f"Gerado: {filepath}")

generate_tone("eat.wav", freq=850)

generate_tone("move.wav", freq=500, duration=0.08)

generate_tone("gameover.wav", freq=120, duration=0.5, volume=0.7)
