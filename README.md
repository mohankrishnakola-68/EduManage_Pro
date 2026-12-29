# 🎓 EduManage Pro

A full-stack Student Management System built using Python, FastAPI, MySQL and Streamlit.

## 📌 Project Overview

EduManage Pro is a web-based student management application that allows users to manage student records through an interactive user interface.

The project follows a REST API-based architecture, where FastAPI handles backend business logic, MySQL stores student information, and Streamlit provides the frontend interface.

## 🚀 Features

- Add new student records
- View all student records
- Retrieve student details using ID
- Update existing student records
- Delete student records
- Input validation using Pydantic
- MySQL database integration
- REST API communication
- Interactive Streamlit user interface
- Tabular display of student records

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| FastAPI | Backend development |
| Streamlit | Frontend development |
| MySQL | Database management |
| Pydantic | Data validation |
| REST API | Application communication |
| Postman | API testing |

## 🏗️ System Architecture

```text
        User
          |
          v
   Streamlit Frontend
          |
          v
      API Client
          |
          v
     FastAPI Backend
          |
          v
     Business Logic
          |
          v
      MySQL Database
```

## 📂 Project Structure

```text
EduManage_Pro/
├── Backend/
│   ├── main.py
│   ├── db.py
│   └── requirement.txt
├── Frontend/
│   ├── app.py
│   ├── api.py
│   └── requirement.txt
├── .gitignore
└── README.md
```

## 🔗 REST API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /student | Create student |
| GET | /students | Get all students |
| GET | /students/{student_id} | Get student by ID |
| PUT | /students/{student_id} | Update student |
| DELETE | /students/{student_id} | Delete student |

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mohankrishnakola-68/EduManage_Pro.git
```

### 2. Open the project

```bash
cd EduManage_Pro
```

### 3. Install backend dependencies

```bash
pip install -r Backend/requirement.txt
```

### 4. Install frontend dependencies

```bash
pip install -r Frontend/requirement.txt
```

### 5. Configure MySQL

Create a MySQL database named `edumanage_pro`.

Configure the database connection using your local MySQL credentials.

### 6. Run the backend

```bash
cd Backend
uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

Swagger API Documentation:

http://127.0.0.1:8000/docs

### 7. Run the frontend

Open another terminal from the project root.

```bash
cd Frontend
streamlit run app.py
```

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- REST API development
- Backend business logic
- Database connectivity
- CRUD operations
- Frontend and backend integration
- Data validation
- API testing
- Modular application development

## 🔮 Future Improvements

- User authentication
- Role-based access control
- Student search and filtering
- Dashboard analytics
- Cloud deployment

## 📸 Application Screenshots

### 1. Student Dashboard
![Dashboard](screenshots/dashboard.png)

### 2. Add Student
![Add Student](screenshots/add_student.png)

### 3. Student Records
![Student Records](screenshots/student_records.png)

### 4. API Documentation
![API Documentation](screenshots/api_documentation.png)

## 👨‍💻 Author

Developed as an independent Python full-stack development project.

GitHub: [mohankrishnakola-68](https://github.com/mohankrishnakola-68)

## ⭐ Support

If you find this project useful, consider giving it a star.
