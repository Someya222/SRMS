# 🎓 Student Result Management System (Tkinter + MySQL)

A simple and user-friendly **Student Result Management System** built with **Python (Tkinter GUI)** and **MySQL**.  

## 🧩 Features

✅ **Add New Students** – Register students with roll number, name, email, phone, course, and semester.  
✅ **View All Students** – See a searchable list of registered students.  
✅ **View Results** – Display marks and grades of all students.  
✅ **Top Performers** – Show top 10 students ranked by average marks.  
✅ **Student Report Card** – Generate a detailed report for any student by roll number.  
✅ **Delete Student** – Remove a student and their related results from the database.  

---

## 🗂️ Project Structure

```
📁 Student_Result_Management/
│
├── main_app.py          # Main GUI application
├── db_connection.py     # Handles database connection
├── queries.py           # Contains SQL query strings
├── database.sql         # SQL script to create and populate database
└── README.md            # Project documentation
```

---

## ⚙️ Installation & Setup

Follow these steps to run the project on your system 👇

### 1️⃣ Install MySQL

Make sure **MySQL Server** is installed and running on your system.

### 2️⃣ Create Database

Open MySQL Command Line or MySQL Workbench, then execute the commands from `database.sql`:

```sql
SOURCE path_to_your_project/database.sql;
```

This will:
- Create a database named `STUDENT_RESULT`
- Create three tables: `STUDENTS`, `SUBJECTS`, `RESULTS`
- Insert some sample data for testing

### 3️⃣ Configure Database Connection

Open **`db_connection.py`** and update your MySQL credentials if needed:

```python
conn = mysql.connector.connect(
    host="localhost",
    user="",         # change if your MySQL username is different
    password="",   # change to your MySQL password
    database=""    # write your db name
)
```

### 4️⃣ Install Required Python Libraries

Run this command in your terminal:

```bash
pip install mysql-connector-python
```

### 5️⃣ Run the Application

Start the main program:

```bash
python main_app.py
```

---

## 🖥️ How It Works

### ➕ Add Student
Enter student details (Roll No, Name, Email, Phone, Course, Semester) and click **ADD STUDENT**.

### 👥 View Students
See a list of all registered students. You can search by **name** or **roll number**.

### 📊 View Results
View all stored exam results with marks and grades.

### 🏆 Top Performers
Displays top 10 students based on their average marks.

### 💳 Student Report Card
Enter a roll number to view the full academic record of a student.

### ❌ Delete Student
Enter a roll number and permanently delete a student along with their result records.

---

## 🧠 Database Design Overview

### Tables Used:
| Table Name | Description |
|-------------|-------------|
| `STUDENTS` | Stores student details like name, roll no, email, phone, course, and semester |
| `SUBJECTS` | Contains list of all subjects |
| `RESULTS` | Stores student marks, linked to both `STUDENTS` and `SUBJECTS` |

### Relationships:
- `RESULTS.ROLL_NO` → `STUDENTS.ROLL_NO`
- `RESULTS.SUBJECT_ID` → `SUBJECTS.SUBJECT_ID`

---

## 🧾 Example Data

### Student Example:
| Roll No | Name | Course | Semester |
|----------|------|--------|-----------|
| 101 | AAYUSH KUMAR | MCA | 6 |

### Result Example:
| Roll No | Subject | Marks | Grade |
|----------|----------|--------|--------|
| 101 | DATABASE MANAGEMENT SYSTEM | 85 | A |

---

## 🪄 Tech Stack

- **Python 3**  
- **Tkinter (GUI Framework)**  
- **MySQL Database**  
- **MySQL Connector Python Library**

---

## 💡 Future Improvements

- Add authentication (Admin login)
- Generate PDF report cards
- Graphical analytics for student performance
- Export data to CSV or Excel

---

## 👨‍💻 Author

**Aayush**  
📧 [aayush@gmail.com]  
💻 Developed as part of the MCA 1st Semester PL/SQL Lab Mini Project  