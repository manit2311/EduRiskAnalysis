import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EduRisk Analytics - Lab 04",
    page_icon="🎓",
    layout="wide"
)

#Check Student file
def load_student_data():
    try:
        data = pd.read_csv("students.csv")
        return data
    except FileNotFoundError:
        st.error(
            "students.csv was not found. Please place it in the same folder as app.py."
        )
        st.stop()

#Student dataframe
student_df = load_student_data()

#get risk function
def get_risk_level(score, attendance):
    if score < 60 or attendance < 60:
        return "High Risk"
    elif score < 75 or attendance < 75:
        return "Medium Risk"
    else:
        return "Low Risk"

student_df["Risk Level"] = student_df.apply(
    lambda row: get_risk_level(
        row["Score"],
        row["Attendance"]
    ),
    axis=1
)

if "risk_history" not in st.session_state:
    st.session_state["risk_history"] = []

total_students = len(student_df)
average_score = student_df["Score"].mean()
average_attendance = student_df["Attendance"].mean()
low_score_students = student_df[student_df["Score"] < 60].shape[0]

#side bar
with st.sidebar:
    st.title("EduRisk Menu")
    selected_page = st.radio(
        "Select Page",
        ["Home", "Dashboard", "Student Data", "Risk Checker", "About"]
    )

# Home page edit
if selected_page == "Home":
    st.title("🎓 EduRisk Analytics")
    st.subheader("Realiable Risk Checkerwith forms and Session State")
    st.write("Welcome to Lab 04.")
    st.write(
        "In this lab, the app improves the risk checker page using"
        "streamit forms , input validation, and session state."
    )
    st.success("Lab 04 app is running successfully!")

# Dashboard page
elif selected_page == "Dashboard":
    st.title("Dashboard Prototype")

    st.write(
        "This dashboard gives a quick overview of student performance "
        "using data loaded from students.csv."
    )

    total_students = len(student_df)
    average_score = student_df["Score"].mean()
    average_attendance = student_df["Attendance"].mean()
    high_risk_students = student_df[
        student_df["Risk Level"] == "High Risk"
    ].shape[0]

    st.subheader("Dashboard Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Students", total_students)

    with col2:
        st.metric("Average Score", round(average_score, 2))

    with col3:
        st.metric("Average Attendance", f"{round(average_attendance, 2)}%")

    with col4:
        st.metric("High Risk", high_risk_students)

    st.subheader("Student Records")
    st.write("This table shows student data loaded from students.csv.")
    st.dataframe(student_df)

    st.subheader("Charts")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.write("Student Score Chart")
        score_chart = student_df.set_index("Student Name")["Score"]
        st.bar_chart(score_chart)

    with chart_col2:
        st.write("Course Count")
        course_count = student_df["Course"].value_counts()
        st.bar_chart(course_count)

    st.info(
        "Ethics Reminder: Academic monitoring should support students, "
        "not label or punish them."
    )

    # Risk Level Count
    with chart_col2:
        st.write("Risk Level Count")

        if len(student_df) > 0:
            risk_count = student_df["Risk Level"].value_counts()

            st.bar_chart(
            risk_count,
            color="#C8A2C8"
        )
        else:
            st.warning("No data available for risk chart.")

# Student data page
elif selected_page == "Student Data":
    st.title("Student Data")

    st.write(
        "This page displays and inspects the dataset loaded from students.csv."
    )

    st.subheader("Data Inspection")

    st.write("Rows and Columns:", student_df.shape)

    st.write("Column Names:")
    st.write(student_df.columns.tolist())

    st.write("First 5 Rows:")
    st.dataframe(student_df.head())

    st.subheader("Full Student Dataset")
    st.dataframe(student_df)

#Risk Checker Page
elif selected_page == "Risk Checker":
    st.title("Single Student Risk Checker")
    
    #Student Quick Check
    st.subheader("Risk Quick Check")
    st.write("Enter a student name to check their currently academic performance.")
    
    with st.form("risk_checker_form1"):
        input_name = st.text_input("Student Name")
        submitted = st.form_submit_button("Search Student")
    
    if submitted:
        # Check whether the student name exists in the CSV
        matched_student = student_df[
            student_df["Student Name"].astype(str).str.strip().str.casefold()
            == input_name.strip().casefold()
        ]
    
        if input_name.strip() == "":
            st.warning("Please enter a student name.")
    
        elif not matched_student.empty:
            # Get the first matching student's information
            student = matched_student.iloc[0]
    
            score = student["Score"]
            attendance = student["Attendance"]
            risk_result = get_risk_level(score, attendance)
    
            st.success("Student found!")
    
            st.write("**Student Name:**", student["Student Name"])
            st.write("**Score:**", score)
            st.write("**Attendance:**", f"{attendance}%")
    
            if risk_result == "Low Risk":
                st.success(f"Risk Level: {risk_result}")
            elif risk_result == "Medium Risk":
                st.warning(f"Risk Level: {risk_result}")
            else:
                st.error(f"Risk Level: {risk_result}")
    
        else:
            st.error("Student not found. Please check the student name.")


    st.subheader("Quick Grade Analytic")
    st.write(
        "Enter student information to check risk level. "
        "The result is based on score and attendance."
    )

    with st.form("risk_checker_form2"):
        input_name = st.text_input("Student Name")
        input_score = st.number_input("Score", 0, 100, 50)
        input_attendance = st.number_input("Attendance", 0, 100, 50)

        submitted = st.form_submit_button("Check Risk")

    if submitted:
       if input_name.strip() == "":
            st.warning("Please enter the student name.")
       else:
            risk_result = get_risk_level(
                input_score,
                input_attendance
            )
            result = {
                "Student Name": input_name.strip(),
                "Score": input_score,
                "Attendance": input_attendance,
                "Risk Level": risk_result
            }

            st.session_state["risk_history"].append(result)
            if risk_result == "Low Risk":
                st.success("Risk Level: Low Risk")
                st.write("Student appears on track.")
            elif risk_result == "Medium Risk":
                st.warning("Risk Level: Medium Risk")
                st.write("Monitor progress and provide guidance.")
            else:
                st.error("Risk Level: High Risk")
                st.write("Student may need additional support.")

    st.write("Student Name:", input_name.strip())
    st.write("Score:", input_score)
    st.write("Attendance:", input_attendance)

    #Recent Risk Chcek
    st.subheader("Recent Risk Checks")
    if len(st.session_state["risk_history"]) > 0:
        history_df = pd.DataFrame(
            st.session_state["risk_history"]
        )

        st.dataframe(history_df)

        if st.button("Clear History"):
             st.session_state["risk_history"] = []
             st.session_state["lastest_risk_result"] = None
             st.success("Risk check history cleared.")
             st.rerun()

    else:
        st.info("No risk checks yet.")

    st.info(
            "This tool is for academic support. Risk results should help students, "
            "not label or punish them."
        )
    #warning 
    st.warning(
        "Ethics Reminder: Risk results should be used as guidance for support, "
        "not as final judgment about a student."
    )

#About Page
else:
    st.title("About")

    st.write("This app is part of Lab 04.")
    st.write("Course: Web App Development for Data Science")
    st.write("Project Theme: EduRisk Analytics")
    st.write("Topic: Forms, Validation, and Session State")

    st.info(
        "This version improves the Risk Checker page using Streamlit forms, "
        "input validation, and session state."
    )

    st.warning(
        "Ethics Reminder: Student risk information should be used responsibly "
        "to support learning and student success."
    )