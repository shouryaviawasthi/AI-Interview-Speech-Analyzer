import whisper
import os

os.environ["PATH"] += os.pathsep + r"C:\Users\shour\Downloads\ffmpeg-8.0.1-essentials_build\ffmpeg-8.0.1-essentials_build\bin"

# Load model once
model = whisper.load_model("base")

def transcribe_audio(file_path):
    """
    Transcribes audio file using Whisper.
    """
    if not os.path.exists(file_path):
        return {"error": "File not found"}
        
    result = model.transcribe(file_path)
    return {
        "text": result["text"],
        "segments": result["segments"],
        "language": result["language"]
    }

if __name__ == "__main__":
    # Test transcription (requires an existing wav file)
    test_file = "temp_audio.wav"
    if os.path.exists(test_file):
        print("Transcribing...")
        print(transcribe_audio(test_file))
    else:
        print(f"Test file {test_file} not found.")
