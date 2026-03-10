# 🎓 Smart Campus Management System (Academic ERP)

A professional, enterprise-grade academic management system designed to streamline university administrative, faculty, and student workflows. This system mimics a real-world University ERP portal with role-based access control, academic performance tracking, and automated risk notifications.

---

## 🚀 Key Features

### 🏛️ Role-Based Access Control (RBAC)
Dedicated portals for three distinct user roles, ensuring secure and private data management:
*   **Administrator**: Manage student & faculty registrations, course curriculum design, and student-course enrollments.
*   **Faculty**: Mark attendance, register assessment marks (Internal/External), and monitor academic risks.
*   **Student**: View real-time attendance percentages and track academic performance with automated marksheets.

### 📊 Academic Analytics & Monitoring
*   **At-Risk Detection**: Automated logic to identify students with low attendance (< 75%) or failing grades (Total < 40).
*   **Smart Attendance Entry**: Faculty can mark attendance for specific courses while tracking the semester duration (Start/End dates).
*   **Assessment Management**: Sophisticated marks entry system for Internal (Max 40) and External (Max 60) examinations.

### ✉️ Automated Notifications
*   Integrated **SMTP Email Service** to periodically alert students of low performance or attendance deficits.

### 📝 Reporting
*   **PDF Marksheet Generation**: Professional, downloadable academic reports for students generated using ReportLab.

---

## 💻 Tech Stack

*   **Backend**: Python (Flask)
*   **Database**: SQLite (SQLAlchemy ORM)
*   **Frontend**: HTML5, CSS3 (Vanilla), JavaScript, Bootstrap 5
*   **Icons/Typography**: Font Awesome, Google Fonts (Roboto)
*   **PDF Engine**: ReportLab
*   **Security**: Werkzeug (Password Hashing), Flask-Login (Session Management)

---

## 🛠️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/madhubalan098/smart-campus.git
cd smart_campus
```

### 2. Create and Activate Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Create a `.env` file in the root directory and configure your SMTP settings for email alerts:
```env
SECRET_KEY=your_secret_key
DATABASE_URL=sqlite:///instance/campus_db.sqlite3

# Email Configurations (Optional)
MAIL_SERVER=smtp.example.com
MAIL_PORT=587
MAIL_USERNAME=your_email@college.edu
MAIL_PASSWORD=your_app_password
MAIL_DEFAULT_SENDER=admin@college.edu
```

### 5. Initialize Database & Run
```bash
python app.py
```
Default Admin Credentials (Initial setup):
*   **Email**: `admin@campus.edu`
*   **Password**: `admin123`

---

## 📂 Project Structure
```text
smart_campus/
│
├── app.py                # Main application entry point
├── models.py             # Database schema (SQLAlchemy)
├── config.py             # App configurations
├── routes/               # Modular routes logic (Auth, Admin, Faculty, Student)
├── templates/            # HTML views (Jinja2 templates)
├── static/               # CSS, JS, and Assets
└── utils/                # Helper services (Email, PDF Generation)
```

---

## 👨‍💻 Developed By
**Madhubalan**  
[GitHub Profile](https://github.com/madhubalan098) | Smart Campus Academic Portal V2

---

*This project was developed with a focus on clean code, modular architecture, and professional UI/UX, making it an ideal showcase for full-stack development skills.*
