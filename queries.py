GET_ALL_STUDENTS = "SELECT * FROM students"

INSERT_STUDENT = "INSERT INTO students (roll_no, name, email, phone, course, semester) VALUES (%s, %s, %s, %s, %s, %s)"

SEARCH_STUDENT_BY_NAME = "SELECT * FROM students WHERE name LIKE %s"
SEARCH_STUDENT_BY_ROLL = "SELECT * FROM students WHERE roll_no = %s"

DELETE_STUDENT_RESULTS = "DELETE FROM results WHERE roll_no = %s"
DELETE_STUDENT = "DELETE FROM students WHERE roll_no = %s"

GET_ALL_RESULTS = """
SELECT s.name, sub.subject_name, r.marks, r.grade
FROM results r
JOIN students s ON r.roll_no = s.roll_no
JOIN subjects sub ON r.subject_id = sub.subject_id
"""

INSERT_RESULT = """
INSERT INTO results (roll_no, subject_id, marks, grade)
VALUES (%s, %s, %s, %s)
"""

TOP_PERFORMERS = """
SELECT s.roll_no, s.name, ROUND(AVG(r.marks),2) AS avg_marks, COUNT(r.subject_id)
FROM results r
JOIN students s ON r.roll_no = s.roll_no
GROUP BY s.roll_no
ORDER BY avg_marks DESC
LIMIT 10
"""

FAILED_STUDENTS = """
SELECT s.roll_no, s.name, sub.subject_name, r.marks, r.grade
FROM results r
JOIN students s ON r.roll_no = s.roll_no
JOIN subjects sub ON r.subject_id = sub.subject_id
WHERE r.grade = 'F'
"""

GET_STUDENT_INFO = "SELECT * FROM students WHERE roll_no = %s"

GET_STUDENT_RESULTS = """
SELECT sub.subject_name, r.marks, r.grade
FROM results r
JOIN subjects sub ON r.subject_id = sub.subject_id
WHERE r.roll_no = %s
"""