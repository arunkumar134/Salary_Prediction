import pandas as pd
import numpy as np
import joblib
import streamlit as st


def main():

    st.title("Salary Prediction")

    st.write(
        "This app predicts employee salary based on employee details"
    )

    # Load model
    model = joblib.load("Salary_pred.pkl")


    # Age
    age = st.number_input(
        "Enter Age",
        min_value=18,
        max_value=70,
        value=25
    )


    # Gender Encoding
    gender = st.selectbox(
        "Select Gender",
        ("Male", "Female")
    )

    if gender == "Male":
        gender = 1
    else:
        gender = 0



    # Education Encoding
    education = st.selectbox(
        "Select Education",
        ("Diploma", "Bachelor", "Master", "PhD")
    )

    education_map = {
        "Diploma": 0,
        "Bachelor": 1,
        "Master": 2,
        "PhD": 4
    }

    education = education_map[education]



    # Experience
    experience = st.number_input(
        "Experience Years",
        min_value=0,
        max_value=50,
        value=2
    )



    # Department Encoding
    department = st.selectbox(
        "Select Department",
        (
            "Operations",
            "IT",
            "Finance",
            "Sales",
            "HR",
            "Marketing"
        )
    )

    department_map = {
        "Operations":0,
        "IT":1,
        "Finance":2,
        "Sales":3,
        "HR":4,
        "Marketing":5
    }

    department = department_map[department]



    # Job Level
    job_level = st.number_input(
        "Job Level",
        min_value=1,
        max_value=5,
        value=1
    )



    # Performance Rating
    performance = st.slider(
        "Performance Rating",
        min_value=1,
        max_value=5,
        value=3
    )



    # Certifications
    certifications = st.number_input(
        "Number of Certifications",
        min_value=0,
        max_value=20,
        value=0
    )



    # Overtime
    overtime = st.number_input(
        "Overtime Hours",
        min_value=0,
        max_value=100,
        value=0
    )



    # Remote Work
    remote = st.selectbox(
        "Remote Work",
        ("No", "Yes")
    )

    if remote == "Yes":
        remote = 1
    else:
        remote = 0



    # City Encoding
    city = st.selectbox(
        "Select City",
        (
            "Hyderabad",
            "Mumbai",
            "Pune",
            "Chennai",
            "Banglore",
            "Delhi"
        )
    )


    city_map = {
        "Hyderabad":0,
        "Mumbai":1,
        "Pune":2,
        "Chennai":3,
        "Banglore":4,
        "Delhi":5
    }

    city = city_map[city]



    # Company Tenure
    tenure = st.number_input(
        "Company Tenure",
        min_value=0,
        max_value=50,
        value=1
    )



    # Projects
    projects = st.number_input(
        "Projects Completed",
        min_value=0,
        max_value=100,
        value=1
    )



    # Skill Score
    skill_score = st.slider(
        "Skill Score",
        min_value=0,
        max_value=100,
        value=50
    )



    # Create dataframe in exact training order

    data_new = pd.DataFrame({

        "Age": [age],
        "Gender": [gender],
        "Education": [education],
        "Experience_Years": [experience],
        "Department": [department],
        "Job_Level": [job_level],
        "Performance_Rating": [performance],
        "Certifications": [certifications],
        "Overtime_Hours": [overtime],
        "Remote_Work": [remote],
        "City": [city],
        "Company_Tenure": [tenure],
        "Projects_Completed": [projects],
        "Skill_Score": [skill_score]

    })



    if st.button("Predict"):

        prediction = model.predict(data_new)

        st.success(
            f"Predicted Salary: {prediction[0]:.2f} LPA"
        )



if __name__ == "__main__":
    main()