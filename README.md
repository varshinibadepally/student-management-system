# Student Management System

A beginner-friendly portfolio web application built with Python, Streamlit and SQLite.

## Features
- Add student records with basic validation
- View dashboard statistics
- Search students by name, email or course
- Update student records
- Delete student records
- Store data in a local SQLite database

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   streamlit run app.py
   ```

The app opens in your browser. The SQLite database file is created automatically.

## Publish online
1. Create a GitHub account and a new **public** repository.
2. Upload `app.py`, `requirements.txt`, and `README.md` (do not upload private student data).
3. Open Streamlit Community Cloud and sign in with GitHub.
4. Choose **Create app**, select your repository and `app.py`, then deploy.
5. Test the public URL in a private/incognito browser window before sharing it.

## Important limitations
This is a learning/portfolio project, not a production-ready college records system. It has no user login, role-based access, backups, or protection for sensitive personal data. Use fictional sample records only in a public demo.
