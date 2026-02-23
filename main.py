from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil
import uuid

# Import our modules
from transcription import transcribe_audio
from analysis import analyze_speech
from scoring import calculate_scores
from recorder import record_audio

app = FastAPI()

# Enable CORS for the dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

TEMP_DIR = "temp_uploads"
os.makedirs(TEMP_DIR, exist_ok=True)

@app.get("/")
def read_root():
    return {"status": "Speech Analysis API is running"}

@app.post("/analyze")
async def process_audio(file: UploadFile = File(...)):
    """
    Endpoint to receive audio file, transcribe it, analyze it, and return scores.
    """
    file_id = str(uuid.uuid4())
    file_path = os.path.join(TEMP_DIR, f"{file_id}_{file.filename}")
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # Pipeline
        transcription = transcribe_audio(file_path)
        analysis = analyze_speech(file_path)
        results = calculate_scores(transcription, analysis)
        
        # Cleanup
        os.remove(file_path)
        
        return {
            "id": file_id,
            "transcription": transcription,
            "analysis": analysis,
            "results": results
        }
    except Exception as e:
        if os.path.exists(file_path):
            os.remove(file_path)
        return {"error": str(e)}

@app.get("/record-and-analyze")
def record_and_process(duration: int = 5):
    """
    Directly record from the server's microphone and analyze.
    """
    filename = f"record_{uuid.uuid4()}.wav"
    record_audio(duration=duration, filename=filename)
    
    try:
        transcription = transcribe_audio(filename)
        analysis = analyze_speech(filename)
        results = calculate_scores(transcription, analysis)
        
        os.remove(filename)
        
        return {
            "transcription": transcription,
            "analysis": analysis,
            "results": results
        }
    except Exception as e:
        if os.path.exists(filename):
            os.remove(filename)
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
