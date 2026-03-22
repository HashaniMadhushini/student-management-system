import tkinter as tk
from tkinter import messagebox
from database import create_tables, connect
from auth import login, register

create_tables()

# ---------- LOGIN WINDOW ----------
def open_main():
    root.destroy()
    main_window()

def handle_login():
    if login(username.get(), password.get()):
        open_main()
    else:
        messagebox.showerror("Error", "Invalid login")

def handle_register():
    if username.get() == "" or password.get() == "":
        messagebox.showerror("Error", "Fill all fields")
        return
    register(username.get(), password.get())
    messagebox.showinfo("Success", "User registered")

root = tk.Tk()
root.title("Login System")
root.geometry("300x200")

username = tk.StringVar()
password = tk.StringVar()

tk.Label(root, text="Username").pack()
tk.Entry(root, textvariable=username).pack()

tk.Label(root, text="Password").pack()
tk.Entry(root, textvariable=password, show="*").pack()

tk.Button(root, text="Login", command=handle_login).pack(pady=5)
tk.Button(root, text="Register", command=handle_register).pack()

# ---------- MAIN WINDOW ----------
def main_window():
    app = tk.Tk()
    app.title("Student Management System")
    app.geometry("400x400")

    def add_student():
        if name.get() == "" or age.get() == "" or course.get() == "":
            messagebox.showerror("Error", "Fill all fields")
            return

        conn = connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students(name, age, course) VALUES (?, ?, ?)",
                       (name.get(), age.get(), course.get()))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Student added")

    def view_students():
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        conn.close()

        output.delete("1.0", tk.END)
        for row in rows:
            output.insert(tk.END, str(row) + "\n")

    name = tk.StringVar()
    age = tk.StringVar()
    course = tk.StringVar()

    tk.Label(app, text="Name").pack()
    tk.Entry(app, textvariable=name).pack()

    tk.Label(app, text="Age").pack()
    tk.Entry(app, textvariable=age).pack()

    tk.Label(app, text="Course").pack()
    tk.Entry(app, textvariable=course).pack()

    tk.Button(app, text="Add Student", command=add_student).pack(pady=5)
    tk.Button(app, text="View Students", command=view_students).pack()

    output = tk.Text(app, height=10)
    output.pack()

    app.mainloop()

root.mainloop()