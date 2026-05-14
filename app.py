from flask import Flask, render_template, request, redirect, session, flash
import os
import mysql.connector
from werkzeug.utils import secure_filename
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

app = Flask(__name__)
app.secret_key = 'secretkey'

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# DB connection
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='sathvika',
        database='jobspark'
    )

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Home route
@app.route('/')
def home():
    return redirect('/login')

# Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            flash("Email already exists.")
            return redirect('/register')

        cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                       (name, email, password))
        conn.commit()
        cursor.close()
        conn.close()
        flash("Registration successful.")
        return redirect('/login')

    return render_template('register.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            return redirect('/dashboard')
        else:
            flash("Invalid credentials.")
            return redirect('/login')

    return render_template('login.html')

# Dashboard
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM notifications WHERE user_id = %s AND is_read = FALSE", (session['user_id'],))
    notifications = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('dashboard.html', name=session['user_name'], notifications=notifications)

# Upload resume and certificate
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        resume = request.files['resume']
        certificate = request.files['certificate']
        salary = request.form['salary']
        location = request.form['location']

        if resume and allowed_file(resume.filename):
            resume_filename = secure_filename(resume.filename)
            resume_path = os.path.join(app.config['UPLOAD_FOLDER'], resume_filename)
            resume.save(resume_path)
        else:
            flash("Invalid resume format.")
            return redirect('/upload')

        if certificate and allowed_file(certificate.filename):
            cert_filename = secure_filename(certificate.filename)
            cert_path = os.path.join(app.config['UPLOAD_FOLDER'], cert_filename)
            certificate.save(cert_path)
        else:
            flash("Invalid certificate format.")
            return redirect('/upload')

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE users SET resume=%s, certificate=%s, expected_salary=%s, preferred_location=%s 
            WHERE id=%s
        """, (resume_filename, cert_filename, salary, location, session['user_id']))
        conn.commit()
        cursor.close()
        conn.close()

        flash("Upload successful.")
        return redirect('/dashboard')

    return render_template('upload.html')

# Job list with matching
@app.route('/jobs')
def job_list():
    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT preferred_location, expected_salary FROM users WHERE id = %s", (session['user_id'],))
    user = cursor.fetchone()

    cursor.execute("SELECT * FROM jobs WHERE location = %s AND salary >= %s",
                   (user['preferred_location'], user['expected_salary']))
    matched_jobs = cursor.fetchall()

    # If no matches, notify
    if not matched_jobs:
        cursor.execute("INSERT INTO notifications (user_id, message) VALUES (%s, %s)",
                       (session['user_id'], "No matching jobs found yet. We will notify you later."))
        conn.commit()

    cursor.close()
    conn.close()
    return render_template('jobs.html', jobs=matched_jobs)

# Admin job post
@app.route('/add-job', methods=['GET', 'POST'])
def add_job():
    if request.method == 'POST':
        title = request.form['job_title']
        company = request.form['company_name']
        location = request.form['location']
        salary = request.form['salary']
        job_type = request.form['job_type']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO jobs (job_title, company_name, location, salary, job_type)
            VALUES (%s, %s, %s, %s, %s)
        """, (title, company, location, salary, job_type))
        conn.commit()
        cursor.close()
        conn.close()

        flash("Job added successfully.")
        return redirect('/add-job')

    return render_template('add_job.html')

# Mark notifications as read
@app.route('/mark-notifications-read')
def mark_notifications_read():
    if 'user_id' not in session:
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE notifications SET is_read = TRUE WHERE user_id = %s", (session['user_id'],))
    conn.commit()
    cursor.close()
    conn.close()

    flash("Notifications marked as read.")
    return redirect('/dashboard')

# Logout
@app.route('/logout')
def logout():
    session.clear()
    flash("Logged out.")
    return redirect('/login')

if __name__ == '__main__':
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.run(debug=True)
