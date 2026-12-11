import streamlit as st
from model.predict import inference, options
st.title("Salary Predictor")
st.write("Enter the employee details to estimate the yearly salary.")
age = st.number_input("Age", options["age_range"][0], options["age_range"][1], 30)
experience = st.number_input("Years of experience", 0.0, float(options["exp_range"][1]), 5.0, step=0.5)
education = st.selectbox("Education level", options["education"])
job_title = st.selectbox("Job title", options["job_titles"])
country = st.selectbox("Country", options["countries"])
if st.button("Predict salary"):
    salary = inference(age, experience, education, job_title, country)
    st.success(f"Estimated salary: ${salary:,.0f} per year")
    st.caption("The model's typical error on test data is about $6,300.")
