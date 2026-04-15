from fastapi import FastAPI, HTTPException
from src.models.roi_engine import ROIEngine
from src.utils.validators import validate_gpa

# Initialize FastAPI app
app = FastAPI(
    title="EduVault AI API",
    description="Backend for a unified student engagement and education financing ecosystem.",
    version="1.0.0"
)

# Initialize the ROI Engine
roi_engine = ROIEngine()

@app.get("/")
def home():
    """Health check endpoint."""
    return {
        "status": "online",
        "message": "Welcome to EduVault AI - Empowering the next generation of Indian scholars."
    }

@app.get("/check-eligibility")
def check_eligibility(name: str, gpa: float, dream_country: str):
    """
    Checks student eligibility based on GPA.
    Includes validation from the utils folder.
    """
    if not validate_gpa(gpa):
        raise HTTPException(status_code=400, detail="Invalid GPA. Must be between 0.0 and 4.0")
    
    status = "Qualified" if gpa >= 3.0 else "Needs Improvement"
    
    return {
        "user": name,
        "gpa": gpa,
        "eligibility_status": status,
        "message": f"Hello {name}, you are {status} for academic programs in {dream_country}."
    }

@app.get("/roi-estimate")
def get_roi(university: str):
    """
    Fetches ROI metrics using the modular ROIEngine.
    This fulfills the 'Trust' layer of the EduVault Flywheel.
    """
    result = roi_engine.calculate_roi(university)
    
    if result is None:
        raise HTTPException(status_code=404, detail="University not found in our database.")
    
    return {
        "university": university,
        "metrics": result,
        "summary": f"An ROI score of {result['score']} indicates a strong return on your educational investment."
    }