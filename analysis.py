import librosa
import numpy as np

def analyze_speech(file_path):
    """
    Analyzes audio for pitch, energy, and pace.
    """
    y, sr = librosa.load(file_path)
    
    # 1. Pitch analysis
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_values = pitches[pitches > 0]
    avg_pitch = np.mean(pitch_values) if len(pitch_values) > 0 else 0
    pitch_variation = np.std(pitch_values) if len(pitch_values) > 0 else 0
    
    # 2. Energy/Volume analysis
    rms = librosa.feature.rms(y=y)
    avg_energy = np.mean(rms)
    energy_variation = np.std(rms)
    
    # 3. Duration
    duration = librosa.get_duration(y=y, sr=sr)
    
    return {
        "avg_pitch": float(avg_pitch),
        "pitch_variation": float(pitch_variation),
        "avg_energy": float(avg_energy),
        "energy_variation": float(energy_variation),
        "duration": float(duration)
    }

if __name__ == "__main__":
    test_file = "temp_audio.wav"
    try:
        results = analyze_speech(test_file)
        print("Analysis Results:", results)
    except Exception as e:
        print(f"Error analyzing: {e}")
