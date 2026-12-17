import sqlite3
from pathlib import Path
import streamlit as st
import pandas as pd

DB_PATH = Path(__file__).with_name("students.db")

st.set_page_config(page_title="Student Management System", page_icon="🎓", layout="wide")

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                year INTEGER NOT NULL,
                phone TEXT
            )
        """)

def fetch_students(search=""):
    with get_connection() as conn:
        if search.strip():
            pattern = f"%{search.strip()}%"
            return pd.read_sql_query(
                """SELECT * FROM students
                   WHERE name LIKE ? OR email LIKE ? OR course LIKE ?
                   ORDER BY student_id DESC""",
                conn, params=(pattern, pattern, pattern)
            )
        return pd.read_sql_query(
            "SELECT * FROM students ORDER BY student_id DESC", conn
        )

def add_student(name, email, course, year, phone):
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO students (name, email, course, year, phone)
               VALUES (?, ?, ?, ?, ?)""",
            (name.strip(), email.strip().lower(), course.strip(), year, phone.strip())
        )

def update_student(student_id, name, email, course, year, phone):
    with get_connection() as conn:
        conn.execute(
            """UPDATE students
               SET name=?, email=?, course=?, year=?, phone=?
               WHERE student_id=?""",
            (name.strip(), email.strip().lower(), course.strip(), year, phone.strip(), student_id)
        )

def delete_student(student_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM students WHERE student_id=?", (student_id,))

initialize_db()
st.title("🎓 Student Management System")
st.caption("A beginner-friendly student records application built with Python, Streamlit and SQLite.")

menu = st.sidebar.radio("Navigation", ["Dashboard", "Add Student", "Manage Students"])
students = fetch_students()

if menu == "Dashboard":
    st.subheader("Dashboard")
    total = len(students)
    course_count = students["course"].nunique() if total else 0
    avg_year = round(students["year"].mean(), 1) if total else "—"
    c1, c2, c3 = st.columns(3)
    c1.metric("Total students", total)
    c2.metric("Courses represented", course_count)
    c3.metric("Average study year", avg_year)
    st.divider()
    st.subheader("Recently added students")
    if total:
        st.dataframe(students.head(8), use_container_width=True, hide_index=True)
    else:
        st.info("No student records yet. Use **Add Student** to create your first record.")

elif menu == "Add Student":
    st.subheader("Add a new student")
    with st.form("add_student_form", clear_on_submit=True):
        name = st.text_input("Full name *")
        email = st.text_input("Email address *")
        course = st.text_input("Course / branch *", placeholder="e.g. B.Tech CSE")
        year = st.selectbox("Year of study *", [1, 2, 3, 4])
        phone = st.text_input("Phone number (optional)")
        submitted = st.form_submit_button("Save student", type="primary")
        if submitted:
            if not name.strip() or not email.strip() or not course.strip():
                st.error("Please fill in all required fields.")
            elif "@" not in email or "." not in email.split("@")[-1]:
                st.error("Please enter a valid email address.")
            else:
                try:
                    add_student(name, email, course, year, phone)
                    st.success("Student added successfully!")
                except sqlite3.IntegrityError:
                    st.error("That email address is already registered.")

elif menu == "Manage Students":
    st.subheader("Search and manage student records")
    search = st.text_input("Search by name, email or course")
    results = fetch_students(search)
    st.dataframe(results, use_container_width=True, hide_index=True)
    st.divider()
    if not results.empty:
        ids = results["student_id"].tolist()
        selected_id = st.selectbox("Choose a student ID to edit or delete", ids)
        selected = results.loc[results["student_id"] == selected_id].iloc[0]
        with st.expander("Edit selected student"):
            with st.form("edit_student_form"):
                new_name = st.text_input("Full name", value=selected["name"])
                new_email = st.text_input("Email address", value=selected["email"])
                new_course = st.text_input("Course / branch", value=selected["course"])
                new_year = st.selectbox("Year of study", [1, 2, 3, 4],
                                        index=int(selected["year"]) - 1)
                new_phone = st.text_input("Phone number", value=selected["phone"] or "")
                save = st.form_submit_button("Update student", type="primary")
                if save:
                    if not new_name.strip() or not new_email.strip() or not new_course.strip():
                        st.error("Name, email and course are required.")
                    else:
                        try:
                            update_student(selected_id, new_name, new_email, new_course,
                                           new_year, new_phone)
                            st.success("Student updated. Refresh the page to see changes.")
                        except sqlite3.IntegrityError:
                            st.error("That email address is already used by another student.")
        with st.expander("Delete selected student"):
            st.warning("Deleting a student record cannot be undone.")
            confirm = st.checkbox(f"I confirm deletion of student ID {selected_id}")
            if st.button("Delete student", disabled=not confirm):
                delete_student(selected_id)
                st.success("Student deleted. Refresh the page to update the table.")
    else:
        st.info("No matching student records found.")

st.sidebar.divider()
st.sidebar.caption("Portfolio project • Python + Streamlit + SQLite")
