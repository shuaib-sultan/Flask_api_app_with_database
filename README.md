# 📝 Flask Notes API with MySQL

A simple RESTful API built using **Flask** and **MySQL**, designed to manage notes (Create, Read, Update, Delete).
This project is part of my journey in backend development using Python.

---

## 📂 Project Structure
api_with_db/
│
├── app/
│ ├── init.py # Create Flask app + register Blueprint
│ ├── routes.py # All API routes for notes
│ ├── database.py # MySQL connection + SQL queries
│ ├── utils.py # Custom JSON response handlers
│ ├── passwords.py # Contains DB password (NOT uploaded to GitHub)
│
└── run_app.py # Entry point to run the server

---

## 🚀 Features

- Create new notes  
- View all notes  
- Get a note by ID  
- Update a note  
- Delete a note  
- Clean JSON responses  
- MySQL database integration  
- Blueprint architecture  
- Fully working CRUD API  

---

## 🛠 Technologies Used

- **Python 3**
- **Flask**
- **MySQL Connector**
- **Blueprint structure**
- **RESTful API principles**

---

## 📦 Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/shuaib-sultan/Flask_api_app.git
cd Flask_api_app
```
### 2️⃣ Create virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate     # Linux/Mac
venv\Scripts\activate        # Windows
```
### 3️⃣ Install requirements
```bash
Copy code
pip install -r requirements.txt
```
### 4️⃣ Create MySQL database

``` sql
Open MySQL and run:

CREATE DATABASE notes;

USE notes;

CREATE TABLE note (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(30) UNIQUE,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
> you shuld have MySql in your PC
### 5️⃣ Add your MySQL password
``` python
Inside:

app/passwords.py

Put:

pass_DB = "your_mysql_password"
```
### 6️⃣ Run the app
```bash
python run_app.py
```
The API will start at:
```bash
http://127.0.0.1:5000
```

---

## 📡 API Endpoints
### ✅ Get all notes
```bash
GET /note/notes
```

### ✅ Get note by ID
```bash 
GET /note/<id>
```

### ✅ Add a new note
```bash
POST /note/
```
JSON body:
``` json
{
  "title": "My new note",
  "content": "Content here..."
}
```
### ✅ Update note
```bash
PUT /note/<id>
```
JSON body:
```json
{
  "title": "Updated title",
  "content": "Updated content"
}
```
### ❌ Delete note
```bash
DELETE /note/<id>
```
---

## 🧩 Future Improvements (Planned)

- Add exception handling.

- Add Docstrings for all modules.

- Use Marshmallow or Pydantic for validation.

- Add authentication system.

- Convert project to MVC structure.

- Add Docker support.

- Write unit tests.

---
## ✨ Author

### **Shuaib Sultan**
GitHub: https://github.com/shuaib-sultan