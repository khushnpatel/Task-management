# 📋 Team Task Tracker

A lightweight web application built with **Flask** and **MySQL** that helps organizations manage employee tasks efficiently. The system allows administrators to assign work, monitor progress, and view task statistics through an intuitive dashboard.

**Author:** Khush N Patel  
**Registration No:** 23BEC10013

---

## ✨ Key Features

- 🔐 Secure role-based authentication
- 📌 Assign tasks to employees
- 📊 Dashboard with real-time task statistics
- ✅ Mark tasks as completed
- 👥 Separate Admin and Manager access
- 📱 Responsive and user-friendly interface

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Python, Flask |
| Database | MySQL |
| Frontend | HTML, CSS, Jinja2 |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```text
team-task-tracker/
│
├── app.py
├── database.sql
├── requirements.txt
├── .env.example
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   └── assign_task.html
├── static/
│   ├── css/
│   └── images/
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd team-task-tracker
```

### 2. Install Required Packages

```bash
pip install -r requirements.txt
```

### 3. Create the Database

```bash
mysql -u root -p < database.sql
```

### 4. Configure Environment Variables

Create a `.env` file by copying `.env.example` and update your MySQL credentials.

### 5. Run the Application

```bash
python app.py
```

The application will be available at:

```text
http://127.0.0.1:5000
```

---

## 👤 Demo Credentials

| Role | Username | Password |
|------|----------|----------|
| Administrator | admin | admin123 |
| Manager | manager | manager123 |

---

## 📸 Application Modules

- Login System
- Task Assignment
- Task Management
- Employee Dashboard
- Task Completion Tracking
- Statistics Dashboard

---

## 📈 Future Improvements

- Email notifications for assigned tasks
- Task deadlines and reminders
- Priority-based task management
- File attachment support
- Search and filter functionality
- Activity logs

---

## 📄 License

This project was developed for academic learning and demonstration purposes at **VIT Bhopal University**.
