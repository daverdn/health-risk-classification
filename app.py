import streamlit as st
import pickle
import pandas as pd

# Load model yang telah dilatih
model = pickle.load(open('model.pkl', 'rb'))

# Input data
st.title("Prediksi Risiko Penyakit")
age = st.number_input("Usia", min_value=18, max_value=100, value=25)
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=22.5)
steps = st.number_input("Langkah Harian", min_value=0, max_value=20000, value=5000)
sleep = st.number_input("Jam Tidur", min_value=0.0, max_value=24.0, value=7.0)
water_intake = st.number_input("Konsumsi Air (L)", min_value=0.0, max_value=10.0, value=2.0)
calories = st.number_input("Konsumsi Kalori", min_value=0, max_value=5000, value=2000)
smoker = st.selectbox("Apakah Anda merokok?", ['Ya', 'Tidak'])
alcohol = st.selectbox("Apakah Anda mengonsumsi alkohol?", ['Ya', 'Tidak'])
resting_hr = st.number_input("Detak Jantung Istirahat", min_value=50, max_value=120, value=70)
systolic_bp = st.number_input("Tekanan Darah Sistolik", min_value=90, max_value=200, value=120)
diastolic_bp = st.number_input("Tekanan Darah Diastolik", min_value=60, max_value=120, value=80)
cholesterol = st.number_input("Kadar Kolesterol", min_value=100, max_value=300, value=200)
family_history = st.selectbox("Riwayat Penyakit Keluarga?", ['Ya', 'Tidak'])

# Ubah input menjadi format yang sesuai untuk model
data = pd.DataFrame([[age, bmi, steps, sleep, water_intake, calories, smoker, alcohol, resting_hr, systolic_bp, diastolic_bp, cholesterol, family_history]],
                    columns=['age', 'bmi', 'daily_steps', 'sleep_hours', 'water_intake_l', 'calories_consumed', 'smoker', 'alcohol', 'resting_hr', 'systolic_bp', 'diastolic_bp', 'cholesterol', 'family_history'])

# Mengubah nilai kategorikal menjadi angka
data['smoker'] = data['smoker'].map({'Ya': 1, 'Tidak': 0})
data['alcohol'] = data['alcohol'].map({'Ya': 1, 'Tidak': 0})
data['family_history'] = data['family_history'].map({'Ya': 1, 'Tidak': 0})

# Tombol prediksi
if st.button("Prediksi"):
    prediction = model.predict(data)
    risk = "Tinggi" if prediction[0] == 1 else "Rendah"
    st.write(f"Risiko Penyakit: {risk}")
