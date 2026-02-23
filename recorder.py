import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np
import time
import os

def record_audio(duration=5, fs=44100, filename="temp_audio.wav"):
    """
    Records audio for a given duration and saves it to a WAV file.
    """
    print(f"Recording for {duration} seconds...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()  # Wait until recording is finished
    print("Recording finished.")
    
    # Save as WAV file
    wav.write(filename, fs, recording)
    return filename

if __name__ == "__main__":
    # Test recording
    output_file = record_audio(duration=3)
    print(f"Saved to {output_file}")
