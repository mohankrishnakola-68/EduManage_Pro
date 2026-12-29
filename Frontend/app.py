
import streamlit as st
import pandas as pd
import requests

from api import (
    get_all_students,
    add_student,
    get_student,
    update_student,
    delete_student
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="EduManage Pro",
    page_icon="🎓",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #0b1020;
    color: #f8fafc;
}

/* Main content */
[data-testid="stMain"] {
    background: #0b1020;
}

/* All normal text */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stMarkdown,
.stCaption {
    color: #e2e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #273449;
}

[data-testid="stSidebar"] * {
    color: #f1f5f9 !important;
}

/* Sidebar radio options */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background: #1b263b;
    padding: 10px;
    border-radius: 8px;
    margin-bottom: 5px;
}

/* Page title */
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #a78bfa !important;
}

.subtitle {
    color: #94a3b8 !important;
    font-size: 15px;
}

/* Input fields */
.stApp input,
.stApp textarea {
    background: #1e293b !important;
    color: #ffffff !important;
    border: 1px solid #475569 !important;
    border-radius: 8px !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Input placeholder */
.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #94a3b8 !important;
    -webkit-text-fill-color: #94a3b8 !important;
}

/* Number input controls */
.stApp [data-testid="stNumberInput"] button {
    background: #334155 !important;
    color: white !important;
}

/* Form and containers */
[data-testid="stForm"] {
    background: #111b30;
    border: 1px solid #334155;
    padding: 25px;
    border-radius: 14px;
}

/* Headings */
h1, h2, h3, h4 {
    color: #f8fafc !important;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(135deg, #172554, #312e81);
    padding: 24px;
    border-radius: 14px;
    border: 1px solid #4f46e5;
    margin-bottom: 15px;
}

.metric-label {
    color: #c7d2fe !important;
    font-size: 14px;
}

.metric-value {
    font-size: 30px;
    font-weight: bold;
    color: #ffffff !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #7c3aed, #4f46e5);
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 9px 20px;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #6d28d9;
    color: white !important;
    border: 1px solid #a78bfa;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #334155;
}

/* Success, warning and error messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Top toolbar */
[data-testid="stHeader"] {
    background: transparent;
}

/* Success notification */
.success-message {
    background: #052e16;
    color: #4ade80 !important;
    border: 1px solid #16a34a;
    padding: 15px 20px;
    border-radius: 10px;
    font-weight: 600;
    margin: 12px 0;
}

/* Error notification */
.error-message {
    background: #450a0a;
    color: #fca5a5 !important;
    border: 1px solid #dc2626;
    padding: 15px 20px;
    border-radius: 10px;
    font-weight: 600;
    margin: 12px 0;
}

/* Warning notification */
.warning-message {
    background: #422006;
    color: #fcd34d !important;
    border: 1px solid #d97706;
    padding: 15px 20px;
    border-radius: 10px;
    font-weight: 600;
    margin: 12px 0;
}

</style>
""", unsafe_allow_html=True)



def show_success(message):
    st.markdown(
        f'<div class="success-message">✅ {message}</div>',
        unsafe_allow_html=True
    )


def show_error(message):
    st.markdown(
        f'<div class="error-message">❌ {message}</div>',
        unsafe_allow_html=True
    )


def show_warning(message):
    st.markdown(
        f'<div class="warning-message">⚠️ {message}</div>',
        unsafe_allow_html=True
    )


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 🎓 EduManage Pro")
    st.caption("STUDENT MANAGEMENT SYSTEM")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Add Student",
            "All Students",
            "Search Student",
            "Update Student",
            "Delete Student"
        ]
    )

    st.divider()
    st.caption("Powered by FastAPI + MySQL")


# ---------------- PAGE TITLE ----------------

st.markdown(
    '<div class="main-title">EduManage Pro</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Student Management Dashboard</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.subheader("Overview")

    try:
        students = get_all_students()

        total_students = len(students)

        total_fees = sum(
            float(s["FEE"]) for s in students
        )

        average_fee = (
            total_fees / total_students
            if total_students > 0 else 0
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Total Students</div>
                <div class="metric-value">{total_students}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Total Fees</div>
                <div class="metric-value">₹{total_fees:,.2f}</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Average Fee</div>
                <div class="metric-value">₹{average_fee:,.2f}</div>
            </div>
            """, unsafe_allow_html=True)

        st.divider()
        st.subheader("Recent Student Records")

        if students:
            df = pd.DataFrame(students)
            st.dataframe(df.tail(5), use_container_width=True)
        else:
            st.info("No student records available.")

    except requests.RequestException as e:
        st.error(f"Unable to connect to backend: {e}")


# ---------------- ADD STUDENT ----------------

elif page == "Add Student":

    st.subheader("Register New Student")
    st.write("Enter the student details below.")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=16, max_value=29, value=18)
        email = st.text_input("Email Address")
        course = st.text_input("Course")
        fee = st.number_input("Course Fee (₹)", min_value=1.0, value=1000.0)

        submitted = st.form_submit_button("Add Student")

        if submitted:

            student = {
                "name": name,
                "age": age,
                "email": email,
                "course": course,
                "fee": fee
            }

            if not name.strip() or not email.strip() or not course.strip():
                st.warning("Please fill in all fields.")

            else:
                try:
                    result = add_student(student)
                    st.success(result.get("message", "Student added successfully!"))

                except requests.RequestException as e:
                    st.error(f"Unable to add student: {e}")


# ---------------- ALL STUDENTS ----------------

elif page == "All Students":

    st.subheader("All Student Records")

    if st.button("Refresh Records"):
        st.rerun()

    try:
        students = get_all_students()

        if students:
            df = pd.DataFrame(students)
            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.caption(f"Total records: {len(students)}")

        else:
            st.info("No student records found.")

    except requests.RequestException as e:
        st.error(f"Unable to fetch records: {e}")


# ---------------- SEARCH STUDENT ----------------


# ---------------- SEARCH STUDENT ----------------

elif page == "Search Student":

    st.subheader("🔍 Search Student")
    st.write("Find student details using their unique ID.")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    if st.button("Search Student"):

        try:
            student = get_student(student_id)

            if student:

                show_success("Student found successfully!")

                # Convert dictionary into a DataFrame
                df = pd.DataFrame([{
                    "Student ID": student["Id"],
                    "Name": student["Name"],
                    "Age": student["age"],
                    "Email": student["email"],
                    "Course": student["Course"],
                    "Course Fee (₹)": student["FEE"]
                }])

                st.markdown("### Student Details")

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

            else:
                show_warning("Student not found.")

        except requests.HTTPError as e:

            if e.response is not None and e.response.status_code == 404:
                show_warning("Student not found.")
            else:
                show_error(f"Search failed: {e}")

        except requests.RequestException as e:
            show_error(f"Backend connection failed: {e}")



# ---------------- UPDATE STUDENT ----------------

elif page == "Update Student":

    st.subheader("Update Student Details")

    student_id = st.number_input(
        "Enter Student ID to Update",
        min_value=1,
        step=1
    )

    if st.button("Load Student"):

        try:
            student = get_student(student_id)

            if student:
                st.session_state["student_to_update"] = student
                st.session_state["update_student_id"] = student_id
            else:
                st.warning("Student not found.")

        except requests.HTTPError as e:
            if e.response is not None and e.response.status_code == 404:
                st.warning("Student not found.")
            else:
                st.error(f"Unable to load student: {e}")

        except requests.RequestException as e:
            st.error(f"Backend connection failed: {e}")

    if "student_to_update" in st.session_state:

        student = st.session_state["student_to_update"]

        with st.form("update_student_form"):

            name = st.text_input("Name", value=student["Name"])
            age = st.number_input(
                "Age",
                min_value=16,
                max_value=29,
                value=int(student["age"])
            )
            email = st.text_input("Email", value=student["email"])
            course = st.text_input("Course", value=student["Course"])
            fee = st.number_input(
                "Fee",
                min_value=1.0,
                value=float(student["FEE"])
            )

            submitted = st.form_submit_button("Save Changes")

            if submitted:

                updated_student = {
                    "name": name,
                    "age": age,
                    "email": email,
                    "course": course,
                    "fee": fee
                }

                if not name.strip() or not email.strip() or not course.strip():
                    st.warning("Please fill in all fields.")

                else:
                    try:
                        result = update_student(
                            st.session_state["update_student_id"],
                            updated_student
                        )

                        st.success(
                            result.get("message", "Student updated successfully!")
                        )

                        del st.session_state["student_to_update"]
                        del st.session_state["update_student_id"]

                    except requests.RequestException as e:
                        st.error(f"Update failed: {e}")


# ---------------- DELETE STUDENT ----------------

elif page == "Delete Student":

    st.subheader("Delete Student Record")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    confirm = st.checkbox("I confirm that I want to delete this student.")

    if st.button("Delete Student", type="primary"):

        if not confirm:
            st.warning("Please confirm before deleting.")

        else:
            try:
                result = delete_student(student_id)
                st.success(
                    result.get("message", "Student deleted successfully!")
                )

            except requests.HTTPError as e:
                if e.response is not None and e.response.status_code == 404:
                    st.warning("Student not found.")
                else:
                    st.error(f"Delete failed: {e}")

            except requests.RequestException as e:
                st.error(f"Backend connection failed: {e}")


# ---------------- FOOTER ----------------

st.divider()

st.caption("EduManage Pro | Student Management System")
