# Internship Management System (IMS)

A REST-API based Internship Management System built with Django + Django REST Framework (DRF).  
This project provides a backend for handling user registration & roles, departments, internships, applications, and dashboard analytics — suitable for real-world internship / placement management scenarios.

## 🧑‍💻 Project Overview

- **User Roles**: Admin, Student, Company (Employer), Mentor  
- **Accounts**: Registration, JWT authentication, user profiles  
- **Departments**: Manage departments (e.g. IT, Marketing, HR) — Admin only  
- **Internships**: Companies create internship positions; internships belong optionally to departments  
- **Applications**: Students apply for internships; companies approve/reject applications  
- **Mentor Assignment**: Mentor can be assigned to a student for a particular internship  
- **Progress Reports**: Students can submit weekly progress reports  
- **Evaluation**: Mentor / Company can evaluate students after internship  
- **Dashboard / Analytics**: Summary stats for Admin, Company, Student  

---

## 📂 Project Structure

internship_management/
│
├── accounts/ # user management, auth, profiles
├── departments/ # department CRUD (Admin only)
├── internship_app/ # internships, applications, mentor assignment, progress, evaluations
├── dashboard/ # analytics & stats endpoints
├── internship_management/ # project settings
└── manage.py


---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone internship_management_drf.git
cd internship_management_drf

2. Create & activate a virtual environment

python3 -m venv venv
source venv/bin/activate      # on MacOS/Linux
# or on Windows:
# venv\Scripts\activate

3. Install dependencies

pip install django djangorestframework djangorestframework