import tkinter as tk
from tkinter import messagebox
import json
import os

FILE = "tasks.json"

# Load tasks
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save tasks
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

tasks = load_tasks()

# Add task
def add_task():
    task = task_entry.get()
    date = date_entry.get()
    time = time_entry.get()

    if task == "" or date == "" or time == "":
        messagebox.showwarning("Warning", "Fill all fields!")
        return

    tasks.append({
        "task": task,
        "date": date,
        "time": time,
        "done": False
    })

    save_tasks(tasks)
    messagebox.showinfo("Success", "Task Added!")
    task_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    time_entry.delete(0, tk.END)
    show_tasks()

# Show tasks
def show_tasks():
    listbox.delete(0, tk.END)
    for i, t in enumerate(tasks):
        status = "Done" if t["done"] else "Pending"
        listbox.insert(tk.END, f"{i+1}. {t['task']} | {t['date']} {t['time']} | {status}")

# Mark done
def mark_done():
    try:
        selected = listbox.curselection()[0]
        tasks[selected]["done"] = True
        save_tasks(tasks)
        show_tasks()
        messagebox.showinfo("Done", "Task marked as done!")
    except:
        messagebox.showwarning("Warning", "Select a task first!")

# Report
def generate_report():
    date = report_entry.get()

    done = 0
    pending = 0

    for t in tasks:
        if t["date"] == date:
            if t["done"]:
                done += 1
            else:
                pending += 1

    messagebox.showinfo("Report", f"Date: {date}\nDone: {done}\nPending: {pending}")

# UI Window
root = tk.Tk()
root.title("To-Do App")
root.geometry("500x500")

# Inputs
tk.Label(root, text="Task").pack()
task_entry = tk.Entry(root, width=40)
task_entry.pack()

tk.Label(root, text="Date (YYYY-MM-DD)").pack()
date_entry = tk.Entry(root, width=40)
date_entry.pack()

tk.Label(root, text="Time (HH:MM)").pack()
time_entry = tk.Entry(root, width=40)
time_entry.pack()

tk.Button(root, text="Add Task", command=add_task).pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=60, height=10)
listbox.pack(pady=10)

tk.Button(root, text="Mark as Done", command=mark_done).pack(pady=5)

# Report
tk.Label(root, text="Report Date (YYYY-MM-DD)").pack()
report_entry = tk.Entry(root, width=40)
report_entry.pack()

tk.Button(root, text="Generate Report", command=generate_report).pack(pady=5)

# Load existing tasks
show_tasks()

root.mainloop()