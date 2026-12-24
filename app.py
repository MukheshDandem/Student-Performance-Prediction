import streamlit as st
import joblib

st.title("Student Performance Prediction System")
attendance = st.slider("Attendance %", 0, 100, 75)
study = st.slider("Study Hours", 0, 12, 5)
sleep = st.slider("Sleep Hours", 0, 12, 7)
previous = st.slider("Previous Marks", 0, 100, 70)
assignment = st.slider("Assignment Score", 0, 100, 70)
quiz = st.slider("Quiz Score", 0, 100, 70)

if st.button("Predict"):
    model = joblib.load("model.pkl")
    scaler = joblib.load("scaler.pkl")
    data = scaler.transform([[attendance, study, sleep, previous, assignment, quiz]])
    result = model.predict(data)
    labels = ["At-Risk", "High", "Moderate"]
    prediction = result[0]
    st.success("Prediction: " + prediction)

    st.subheader("Factor Analysis")
    if attendance < 60:
        st.write("- Low attendance is affecting performance.")
    if study < 3:
        st.write("- Study hours are very low.")
    if sleep < 6:
        st.write("- Sleep hours are low.")
    if previous < 50:
        st.write("- Previous marks are low, revise basics.")
    if assignment < 50:
        st.write("- Assignment score is low.")
    if quiz < 50:
        st.write("- Quiz score is low, practice tests needed.")
    if attendance >= 60 and study >= 3 and previous >= 50:
        st.write("- Main factors are in good range.")

    st.subheader("Intervention Recommendations")
    if prediction == "At-Risk":
        st.warning("Needs immediate support: teacher mentoring, extra classes, attendance plan and weekly checking.")
    elif prediction == "Moderate":
        st.info("Average performance: regular study plan and quiz practice can improve to High.")
    else:
        st.success("Good performance: continue routine and try advanced activities.")
