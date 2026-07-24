import streamlit as st
import pandas as pd


st.title("🎓 Student Registration Portal")


# Student Details
name = st.text_input("Enter Student Name")


age = st.number_input("Enter Age", min_value=16, max_value=30, value=18)


gender = st.radio("Select Gender", ["Male", "Female", "Other"])


department = st.selectbox(
    "Select Department",
    ["BCA", "B.Sc", "B.Com", "MCA"]
)


subjects = st.multiselect(
    "Choose Subjects",
    ["Python", "Java", "DBMS", "Data Science", "AI"]
)


admission_date = st.date_input("Date of Admission")


photo = st.file_uploader(
    "Upload Profile Photo",
    type=["jpg", "jpeg", "png"]
)


# Register Button
if st.button("Register"):


    st.success("Student Registered Successfully!")


    # Create table
    data = {
        "Field": [
            "Name",
            "Age",
            "Gender",
            "Department",
            "Subjects",
            "Admission Date"
        ],
        "Value": [
            name,
            age,
            gender,
            department,
            ", ".join(subjects),
            admission_date
        ]
    }


    df = pd.DataFrame(data)


    st.table(df)


    if photo is not None:
        st.image(photo, width=150)
