def calculate_scores(transcription_data, analysis_data):
    """
    Calculates scores and generates feedback based on transcription and analysis.
    """
    text = transcription_data.get("text", "")
    duration = analysis_data.get("duration", 0)
    
    # 1. Pace Calculation (Words per minute)
    word_count = len(text.split())
    wpm = (word_count / duration * 60) if duration > 0 else 0
    
    # Pace Score (Target ~130-160 WPM for clear speech)
    pace_score = 100
    if wpm < 110:
        pace_score = max(0, 100 - (110 - wpm) * 2)
        pace_feedback = "Try speaking a bit faster to keep your audience engaged."
    elif wpm > 170:
        pace_score = max(0, 100 - (wpm - 170) * 2)
        pace_feedback = "You're speaking quite fast! Slow down slightly for better clarity."
    else:
        pace_feedback = "Your speaking pace is excellent."

    # 2. Filler Word Detection
    fillers = ["um", "uh", "ah", "like", "you know", "actually"]
    filler_count = sum(text.lower().count(f" {f} ") for f in fillers)
    filler_score = max(0, 100 - (filler_count * 10))
    filler_feedback = f"Found {filler_count} filler words. " + ("Great job avoiding them!" if filler_count == 0 else "Try to use fewer filler words.")

    # 3. Energy Consistency
    energy_var = analysis_data.get("energy_variation", 0)
    energy_score = max(0, 100 - (energy_var * 500)) # Heuristic
    energy_feedback = "Your volume is consistent." if energy_score > 70 else "Try to maintain a more steady volume."

    # Overall Score
    overall_score = (pace_score + filler_score + energy_score) / 3

    return {
        "overall": round(overall_score, 2),
        "metrics": {
            "pace": {"score": round(pace_score, 2), "value": round(wpm, 2), "unit": "WPM", "feedback": pace_feedback},
            "clarity": {"score": round(filler_score, 2), "value": filler_count, "unit": "fillers", "feedback": filler_feedback},
            "energy": {"score": round(energy_score, 2), "value": round(energy_var, 4), "unit": "std", "feedback": energy_feedback}
        }
    }
