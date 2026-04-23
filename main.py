from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np

app = FastAPI(title="Placement Prediction API")

# Muat model
model_clf = joblib.load('model_classification.pkl')
model_reg = joblib.load('model_regression.pkl')

class StudentData(BaseModel):
    ssc_percentage: float
    hsc_percentage: float
    degree_percentage: float
    extracurricular_activities: str
    gender: str
    cgpa: float
    entrance_exam_score: float
    technical_skill_score: float
    soft_skill_score: float
    internship_count: int
    live_projects: int
    work_experience_months: int
    certifications: int
    attendance_percentage: float
    backlogs: int

@app.get("/")
def home():
    return {"message": "API is Ready"}

@app.post("/predict")
def predict(data: StudentData):
    input_df = pd.DataFrame([data.dict()])
    
    try:
        raw_status = model_clf.predict(input_df)[0]
        raw_salary = model_reg.predict(input_df)[0]
        
        # LOGIKA BARU: Cek apakah hasilnya 1 atau "Placed"
        # Kita ubah ke string dulu agar aman saat dicek
        str_status = str(raw_status)
        
        if str_status == "1" or str_status == "Placed":
            status_final = "Placed"
            salary_final = float(raw_salary)
        else:
            status_final = "Not Placed"
            salary_final = 0.0

        return {
            "prediction_results": {
                "placement_status": status_final,
                "estimated_salary_lpa": round(salary_final, 2)
            }
        }
    except Exception as e:
        return {"error": f"Terjadi kesalahan: {str(e)}"}