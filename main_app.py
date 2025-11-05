import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import connect_db
import queries as q


def calculate_grade(marks):
    if marks >= 90:
        return 'A+'
    elif marks >= 80:
        return 'A'
    elif marks >= 70:
        return 'B'
    elif marks >= 60:
        return 'C'
    elif marks >= 50:
        return 'D'
    else:
        return 'F'


root = tk.Tk()
root.title("Student Result Management System")
root.geometry("1100x650")

sidebar = tk.Frame(root, bg="#f0f0f0", width=200)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

content_frame = tk.Frame(root, bg="white")
content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)


def view_students():
    for w in content_frame.winfo_children():
        w.destroy()
    tk.Label(content_frame, text="👥 All Registered Students",
             font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    search_frame = tk.Frame(content_frame, bg="white")
    search_frame.pack(pady=5, fill="x", padx=20)

    search_entry = tk.Entry(search_frame, width=40, font=("Arial", 12))
    search_entry.pack(side=tk.LEFT, fill="x", expand=True, ipady=4)

    def perform_search():
        for row in table.get_children():
            table.delete(row)
        
        search_term = search_entry.get()
        conn = connect_db()
        if conn is None:
            return
        cur = conn.cursor()

        if not search_term:
            cur.execute(q.GET_ALL_STUDENTS)
        elif search_term.isdigit():
            cur.execute(q.SEARCH_STUDENT_BY_ROLL, (int(search_term),))
        else:
            like_term = f"%{search_term}%"
            cur.execute(q.SEARCH_STUDENT_BY_NAME, (like_term,))

        for row in cur.fetchall():
            table.insert("", tk.END, values=tuple(row))
        conn.close()
    
    search_button = tk.Button(search_frame, text="Search", command=perform_search, font=("Arial", 11))
    search_button.pack(side=tk.LEFT, padx=5)
    
    def show_all():
        search_entry.delete(0, tk.END)
        perform_search()
        
    show_all_button = tk.Button(search_frame, text="Show All", command=show_all, font=("Arial", 11))
    show_all_button.pack(side=tk.LEFT, padx=5)

    table_frame = tk.Frame(content_frame)
    table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    table = ttk.Treeview(table_frame, columns=("Roll", "Name", "Email", "Phone", "Course", "Sem"), show='headings')
    for c in ("Roll", "Name", "Email", "Phone", "Course", "Sem"):
        table.heading(c, text=c)
        table.column(c, width=100)
    table.pack(fill=tk.BOTH, expand=True)

    perform_search()


def add_student():
    for w in content_frame.winfo_children():
        w.destroy()
    tk.Label(content_frame, text="➕ Add Student",
             font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    fields = ["Roll No", "Name", "Email", "Phone", "Course", "Semester"]
    entries = {}
    form_frame = tk.Frame(content_frame, bg="white")
    form_frame.pack()
    
    for f in fields:
        frame = tk.Frame(form_frame, bg="white")
        frame.pack(pady=5)
        tk.Label(frame, text=f+":", width=12, anchor="w", bg="white", font=("Arial", 11)).pack(side=tk.LEFT)
        e = tk.Entry(frame, width=30, font=("Arial", 11))
        e.pack(side=tk.LEFT)
        entries[f] = e

    def save_student():
        data = tuple(entries[f].get() for f in fields)
        if "" in data:
            messagebox.showerror("Error", "All fields are required!")
            return
        conn = connect_db()
        if conn is None:
            messagebox.showerror("Database Error", "Failed to connect to the database.")
            return
        try:
            cur = conn.cursor()
            cur.execute(q.INSERT_STUDENT, data)
            conn.commit()
            messagebox.showinfo("Success", "Student added successfully!")
            for e in entries.values():
                e.delete(0, tk.END)
        except Exception as e:
            conn.rollback()
            messagebox.showerror("Database Error", f"Failed to add student:\n{e}")
        finally:
            conn.close()

    tk.Button(content_frame, text="ADD STUDENT", bg="#28a745",
              fg="white", command=save_student, font=("Arial", 12, "bold"), relief="flat", padx=10).pack(pady=20)


def view_results():
    for w in content_frame.winfo_children():
        w.destroy()
    tk.Label(content_frame, text="📊 All Exam Results",
             font=("Arial", 16, "bold"), bg="white").pack(pady=10)
             
    table_frame = tk.Frame(content_frame)
    table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    table = ttk.Treeview(table_frame, columns=("Student", "Subject", "Marks", "Grade"), show='headings')
    for c in ("Student", "Subject", "Marks", "Grade"):
        table.heading(c, text=c)
    table.pack(fill=tk.BOTH, expand=True)

    conn = connect_db()
    if conn is None:
        messagebox.showerror("Database Error", "Failed to connect to the database.")
        return
    cur = conn.cursor()
    cur.execute(q.GET_ALL_RESULTS)
    for row in cur.fetchall():
        table.insert("", tk.END, values=tuple(row))
    conn.close()


def top_performers():
    for w in content_frame.winfo_children():
        w.destroy()
    tk.Label(content_frame, text="🏆 Top Performers",
             font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    table_frame = tk.Frame(content_frame)
    table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    table = ttk.Treeview(table_frame, columns=("Rank", "Roll", "Name", "Avg Marks", "Subjects"), show='headings')
    for c in ("Rank", "Roll", "Name", "Avg Marks", "Subjects"):
        table.heading(c, text=c)
    table.pack(fill=tk.BOTH, expand=True)

    conn = connect_db()
    if conn is None:
        messagebox.showerror("Database Error", "Failed to connect to the database.")
        return
    cur = conn.cursor()
    cur.execute(q.TOP_PERFORMERS)
    rank = 1
    for row in cur.fetchall():
        table.insert("", tk.END, values=(rank, *row))
        rank += 1
    conn.close()


def student_report_card():
    for w in content_frame.winfo_children():
        w.destroy()
    tk.Label(content_frame, text="💳 Student Report Card",
             font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    search_frame = tk.Frame(content_frame, bg="white")
    search_frame.pack(pady=10)
    tk.Label(search_frame, text="Enter Roll No:", font=("Arial", 11), bg="white").pack(side=tk.LEFT, padx=5)
    roll_no_entry = tk.Entry(search_frame, width=20, font=("Arial", 11))
    roll_no_entry.pack(side=tk.LEFT, padx=5, ipady=4)

    info_frame = tk.Frame(content_frame, bg="white", padx=20)
    info_frame.pack(pady=10, fill="x")
    
    results_frame = tk.Frame(content_frame, bg="white", padx=20)
    results_frame.pack(pady=10, fill="both", expand=True)
    
    results_title = tk.Label(results_frame, text="Academic Results:", font=("Arial", 14, "bold"), bg="white")
    
    table = ttk.Treeview(results_frame, columns=("Subject", "Marks", "Grade"), show='headings')
    for c in ("Subject", "Marks", "Grade"):
        table.heading(c, text=c)

    def fetch_report():
        for w in info_frame.winfo_children():
            w.destroy()
        table.delete(*table.get_children())
        table.pack_forget()
        results_title.pack_forget()

        roll_no = roll_no_entry.get()
        if not roll_no.isdigit():
            messagebox.showerror("Error", "Roll No must be a number.")
            return

        conn = connect_db()
        if conn is None:
            messagebox.showerror("Database Error", "Failed to connect to database.")
        else:
            cur = conn.cursor()
            cur.execute(q.GET_STUDENT_INFO, (roll_no,))
            student_info = cur.fetchone()

            if not student_info:
                messagebox.showerror("Not Found", "No student found with that Roll No.")
            else:
                tk.Label(info_frame, text=f"Name: {student_info[1]}", font=("Arial", 12), bg="white").pack(anchor="w")
                tk.Label(info_frame, text=f"Email: {student_info[2]}", font=("Arial", 12), bg="white").pack(anchor="w")
                tk.Label(info_frame, text=f"Phone: {student_info[3]}", font=("Arial", 12), bg="white").pack(anchor="w")
                tk.Label(info_frame, text=f"Course: {student_info[4]} (Sem: {student_info[5]})", font=("Arial", 12), bg="white").pack(anchor="w")
                
                results_title.pack(pady=5, anchor="w")
                table.pack(fill=tk.BOTH, expand=True)

                cur.execute(q.GET_STUDENT_RESULTS, (roll_no,))
                rows = cur.fetchall()
                
                if not rows:
                    table.insert("", tk.END, values=("No results found", "-", "-"))
                else:
                    for row in rows:
                        table.insert("", tk.END, values=tuple(row))
            conn.close()

    search_button = tk.Button(search_frame, text="Fetch Report", command=fetch_report, font=("Arial", 11))
    search_button.pack(side=tk.LEFT, padx=5)


def delete_student_page():
    for w in content_frame.winfo_children():
        w.destroy()
    tk.Label(content_frame, text="❌ Delete Student",
             font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    delete_frame = tk.Frame(content_frame, bg="white")
    delete_frame.pack(pady=20)
    
    tk.Label(delete_frame, text="Enter Roll No:", font=("Arial", 11), bg="white").pack(side=tk.LEFT, padx=5)
    roll_no_entry = tk.Entry(delete_frame, width=20, font=("Arial", 11))
    roll_no_entry.pack(side=tk.LEFT, padx=5, ipady=4)
    
    def perform_delete():
        roll_no = roll_no_entry.get()
        if not roll_no.isdigit():
            messagebox.showerror("Error", "Roll No must be a number.")
            return

        conn = connect_db()
        if conn is None:
            messagebox.showerror("Database Error", "Failed to connect to database.")
        else:
            cur = conn.cursor()
            cur.execute(q.GET_STUDENT_INFO, (roll_no,))
            student_info = cur.fetchone()
            
            if not student_info:
                messagebox.showerror("Not Found", "No student found with that Roll No.")
                conn.close()
            else:
                student_name = student_info[1]
                confirm = messagebox.askyesno(
                    "Confirm Delete",
                    f"Are you sure you want to delete this student?\n\n"
                    f"Roll No: {roll_no}\n"
                    f"Name: {student_name}\n\n"
                    f"WARNING: This will delete the student AND all their associated results. This action cannot be undone."
                )
                if not confirm:
                    conn.close()
                    return
                try:
                    conn.autocommit = False
                    cur.execute(q.DELETE_STUDENT_RESULTS, (roll_no,))
                    cur.execute(q.DELETE_STUDENT, (roll_no,))
                    conn.commit()
                    messagebox.showinfo("Success", f"Student '{student_name}' (Roll: {roll_no}) has been deleted.")
                    roll_no_entry.delete(0, tk.END)
                except Exception as e:
                    conn.rollback()
                    messagebox.showerror("Error", f"An error occurred: {e}")
                finally:
                    conn.autocommit = True
                    conn.close()

    delete_button = tk.Button(
        delete_frame, text="DELETE STUDENT", command=perform_delete, font=("Arial", 11, "bold"), bg="#dc3545", fg="white", relief="flat")
    delete_button.pack(side=tk.LEFT, padx=10)


def create_nav_button(text, command):
    return tk.Button(sidebar, text=text, command=command, width=20, font=("Arial", 12), 
                     anchor="w", padx=15, pady=5, relief="flat", bg="#f0f0f0", activebackground="#ddd")

create_nav_button("View Students", view_students).pack(pady=5)
create_nav_button("Add Student", add_student).pack(pady=5)
create_nav_button("View Results", view_results).pack(pady=5)
create_nav_button("Top Performers", top_performers).pack(pady=5)
create_nav_button("Student Report", student_report_card).pack(pady=5)
create_nav_button("Delete Student", delete_student_page).pack(pady=5)

view_students()
root.mainloop()