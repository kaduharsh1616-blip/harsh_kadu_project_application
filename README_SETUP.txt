STUDENT PLACEMENT SYSTEM - LOCAL SETUP

1) Install Python (use the Python version already working with your Django installation).
2) Extract this ZIP and open a terminal in the StudentPlacementStarter folder.
3) Create and activate a virtual environment:
   py -m venv venv
   PowerShell: .\venv\Scripts\Activate.ps1
   If PowerShell blocks activation, run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
   .\venv\Scripts\Activate.ps1
4) Install packages:
   pip install -r requirements.txt
5) Create a MySQL database:
   CREATE DATABASE student_placement CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
6) Copy .env.example to .env and enter your MySQL username/password.
7) Create database tables:
   python manage.py makemigrations accounts jobs applications
   python manage.py migrate
8) Create admin:
   python manage.py createsuperuser
   Enter email and password.
9) Start:
   python manage.py runserver

STUDENT URLS
Login: http://127.0.0.1:8000/
Register: http://127.0.0.1:8000/register/
Dashboard: http://127.0.0.1:8000/dashboard/

ADMIN
http://127.0.0.1:8000/admin/
- Log in with the superuser email/password.
- Open Users and select newly registered students. Use action "Approve selected student accounts".
- Open Jobs and add a job. Required skills must be comma-separated, for example: Python, SQL, Django.
- Open Job applications to review applications and change status.

ELIGIBILITY RULE
- Student CGPA must be greater than or equal to job minimum CGPA.
- Every skill in Required Skills must appear in the student's Skills or Technical Skills fields (case-insensitive, comma-separated).
- Good-to-have skills are informational only.
- A student can apply to the same job only once.
- Resume must be a PDF and maximum 5 MB.

IMPORTANT
- This is a learning/college project starter, not production-ready.
- For a fresh Django project, set AUTH_USER_MODEL before the first migration. Do not switch to this custom user model after migrating an existing database with a different user model.
- If you already have tables/migrations in your current project, back up your database first and do not blindly replace existing migrations.
- This starter intentionally does not include AI resume scoring, email OTP, password reset, or company accounts.
