import streamlit as st
import joblib
import pandas as pd
import plotly.express as px # Gunakan ini untuk visualisasi

st.set_page_config(page_title="Monolithic Predictor", layout="wide")

st.title("🏛️ Monolithic Placement App")
st.info("Pada arsitektur ini, Model .pkl dimuat langsung di dalam Streamlit.")

# 1. Load Model Secara Langsung
model_clf = joblib.load('model_classification.pkl')
model_reg = joblib.load('model_regression.pkl')

# 2. UI Layout
with st.sidebar:
    st.header("Input Data Mahasiswa")
    cgpa = st.slider("CGPA", 0.0, 10.0, 8.0)
    tech_score = st.slider("Technical Skill", 0, 100, 75)
    ssc = st.number_input("SSC %", 0, 100, 70)
    # ... (tambahkan input lainnya sesuai kebutuhan)
    
# 3. Prediksi Langsung (Tanpa API)
input_df = pd.DataFrame([{
    "ssc_percentage": ssc, "hsc_percentage": 70, "degree_percentage": 70,
    "extracurricular_activities": "Yes", "gender": "Male", "cgpa": cgpa,
    "entrance_exam_score": 75, "technical_skill_score": tech_score,
    "soft_skill_score": 80, "internship_count": 1, "live_projects": 1,
    "work_experience_months": 6, "certifications": 2, 
    "attendance_percentage": 90, "backlogs": 0
}])

if st.button("Jalankan Prediksi Monolitik"):
    res_status = model_clf.predict(input_df)[0]
    res_salary = model_reg.predict(input_df)[0]
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Status Penempatan", "Placed" if str(res_status) in ["1", "Placed"] else "Not Placed")
    with col2:
        st.metric("Estimasi Gaji", f"{res_salary:.2f} LPA")

    # 4. Data Visualization (Syarat Bobot 25%)
    st.subheader("Visualisasi Skill Mahasiswa")
    viz_data = pd.DataFrame({
        "Kategori": ["CGPA (x10)", "Tech Skill", "Soft Skill"],
        "Skor": [cgpa*10, tech_score, 80]
    })
    fig = px.bar(viz_data, x="Kategori", y="Skor", color="Kategori")
    st.plotly_chart(fig)