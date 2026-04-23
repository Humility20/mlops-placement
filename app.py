import streamlit as st
import requests

st.set_page_config(page_title="Humi Placement Predictor", layout="centered")

st.title("🎓 Student Placement & Salary Predictor")
st.write("Masukkan data mahasiswa di bawah ini untuk memprediksi status penempatan kerja.")

# Form Input
with st.form("student_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        ssc = st.number_input("SSC Percentage", 0.0, 100.0, 75.0)
        hsc = st.number_input("HSC Percentage", 0.0, 100.0, 70.0)
        degree = st.number_input("Degree Percentage", 0.0, 100.0, 72.0)
        cgpa = st.number_input("CGPA", 0.0, 10.0, 8.5)
        entrance = st.number_input("Entrance Exam Score", 0.0, 100.0, 80.0)
        gender = st.selectbox("Gender", ["Male", "Female"])
        extra = st.selectbox("Extracurricular Activities", ["Yes", "No"])
        
    with col2:
        tech_score = st.number_input("Technical Skill Score", 0.0, 100.0, 85.0)
        soft_score = st.number_input("Soft Skill Score", 0.0, 100.0, 80.0)
        internships = st.number_input("Internship Count", 0, 10, 1)
        projects = st.number_input("Live Projects", 0, 10, 2)
        work_exp = st.number_input("Work Experience (Months)", 0, 60, 6)
        certs = st.number_input("Certifications", 0, 20, 3)
        attendance = st.number_input("Attendance %", 0.0, 100.0, 95.0)
        backlogs = st.number_input("Backlogs", 0, 20, 0)

    submitted = st.form_submit_button("Predict Now")

if submitted:
    payload = {
        "ssc_percentage": ssc, "hsc_percentage": hsc, "degree_percentage": degree,
        "extracurricular_activities": extra, "gender": gender, "cgpa": cgpa,
        "entrance_exam_score": entrance, "technical_skill_score": tech_score,
        "soft_skill_score": soft_score, "internship_count": internships,
        "live_projects": projects, "work_experience_months": work_exp,
        "certifications": certs, "attendance_percentage": attendance,
        "backlogs": backlogs
    }
    
    try:
        # Panggil FastAPI
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        res = response.json()
        
        status = res['prediction_results']['placement_status']
        salary = res['prediction_results']['estimated_salary_lpa']
        
        st.divider()
        if status == "Placed":
            st.success(f"HASIL: Mahasiswa diprediksi LULUS (Placed)! 🎉")
            st.metric("Estimasi Gaji", f"{salary} LPA")
        else:
            st.error(f"HASIL: Mahasiswa diprediksi BELUM LULUS (Not Placed).")
            st.info("Saran: Tingkatkan CGPA dan kurangi backlogs.")
            
    except Exception as e:
        st.error("Gagal terhubung ke API. Pastikan uvicorn main:app --reload masih jalan di terminal sebelah!")