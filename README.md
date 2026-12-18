# Job Spark | Job Portal & Matching System

**A Web-Based Job Portal for Simplifying Job Discovery**

## Overview

**Job Spark** is a web-based job portal developed as an academic group project. The application aims to simplify job discovery by helping users explore opportunities based on their preferred location and expected salary.

Users can create accounts, manage their profiles, upload resumes and certificates, specify job preferences, and view available job opportunities.

The system uses a location- and salary-based matching approach to display relevant job listings.

## Key Features

- **User Registration:** Allows new users to create an account.
- **User Login:** Provides login functionality for registered users.
- **Personalized Dashboard:** Displays user information and notifications.
- **Resume Upload:** Allows users to upload their resumes.
- **Certificate Upload:** Supports certificate document uploads.
- **Job Preferences:** Stores expected salary and preferred location.
- **Job Matching:** Filters available jobs based on location and salary preferences.
- **Job Listings:** Displays available job opportunities and details.
- **Notification System:** Displays notifications when no matching jobs are found.
- **Job Posting:** Provides functionality to add job listings.

## Technology Stack

| Category                | Technologies       |
| ----------------------- | ------------------ |
| Frontend                | HTML5, CSS3        |
| Backend                 | Python, Flask      |
| Database                | MySQL              |
| Template Engine         | Jinja2             |
| Database Connectivity   | MySQL Connector    |
| Version Control         | Git, GitHub        |
| Development Environment | Visual Studio Code |

## Application Screenshots

The following screenshots demonstrate the main interfaces of Job Spark.

### 1. Login Page

![Job Spark Login](screenshots/Login.png)

### 2. Registration Page

![Job Spark Registration](screenshots/Registration.png)

### 3. Job Listings

![Job Spark Jobs](screenshots/jobs.png)

### 4. Job Posting

![Job Spark Job Posting](screenshots/new%20job%20post.png)

### 5. Notification System

![Job Spark Notifications](screenshots/Notification.png)

## How It Works

The application follows a simple job discovery workflow:

1. **Register:** New users create an account.
2. **Login:** Registered users log in to the application.
3. **Dashboard:** Users access their personalized dashboard.
4. **Upload Documents:** Users upload their resumes and certificates.
5. **Set Preferences:** Users provide their expected salary and preferred location.
6. **Find Jobs:** The application checks available job listings against the saved preferences.
7. **View Results:** Matching job opportunities are displayed.
8. **Notifications:** If no matching opportunities are found, a notification is generated.

## Project Structure

```text
Job_spark/
│
├── screenshots/
│   ├── Login.png
│   ├── Registration.png
│   ├── jobs.png
│   ├── new job post.png
│   └── Notification.png
│
├── static/
│   └── style.css
│
├── templates/
│   ├── add_job.html
│   ├── dashboard.html
│   ├── home.html
│   ├── jobs.html
│   ├── login.html
│   ├── register.html
│   └── upload.html
│
├── uploads/
│
├── app.py
├── config.py
├── models.py
├── requirements.txt
└── README.md
```

## Installation and Setup

Follow these steps to run Job Spark on your local machine.

### Prerequisites

Install the following software:

- Python 3
- MySQL Server
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/bikkannagarisathvika/Job-Spark.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Job-Spark
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure the MySQL Database

1. Start your MySQL server.
2. Create the database required by the application.
3. Create the required tables based on the application queries.
4. Configure the database connection securely.
5. Ensure that the database is ready before starting the application.

**Note:** The database schema and secure configuration must be prepared according to the project source code. Never upload database passwords, secret keys, or other sensitive credentials to GitHub.

### Step 7: Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Future Enhancements

The following improvements can further enhance Job Spark:

- Implement secure password hashing and authentication.
- Introduce role-based access control for job seekers and administrators.
- Implement automated notifications when new matching jobs become available.
- Add advanced job search and filtering options.
- Improve resume and certificate upload validation.
- Enhance database design and configuration management.
- Develop a responsive interface for mobile devices.

## Project Information

| Detail       | Information                                                                   |
| ------------ | ----------------------------------------------------------------------------- |
| Project Name | Job Spark                                                                     |
| Project Type | Academic Group Project                                                        |
| Domain       | Web Development                                                               |
| Backend      | Python Flask                                                                  |
| Database     | MySQL                                                                         |
| Repository   | [View Job Spark on GitHub](https://github.com/bikkannagarisathvika/Job-Spark) |

---

\<p align="center">
&#x20; \<strong>Job Spark\</strong>
&#x20; \<br>
&#x20; Making Job Discovery Simpler and More Organized.
\</p>
