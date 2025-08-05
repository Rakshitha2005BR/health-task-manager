import tkinter as tk
from tkinter import messagebox
import datetime
import random
import os

# Global
reminded_tasks = []
TASK_FILE = "tasks.txt"

# Motivational Quotes
QUOTES = [
    "Take care of your body. It's the only place you have to live.",
    "Health is wealth!",
    "A little progress each day adds up to big results.",
    "Self-care is how you take your power back.",
    "Your body deserves the best."
]

# Default health tasks
default_tasks = [
    "Drink 2L of water",
    "Walk 5,000 steps",
    "Take BP medicine at 9 AM",
    "Stretch for 10 minutes",
    "Meditate before bed"
]

tasks = []

def show_motivation():
    quote = random.choice(QUOTES)
    messagebox.showinfo("💡 Daily Health Quote", quote)

def add_task():
    task = entry.get()
    if task:
        tasks.append((task, False))
        entry.delete(0, tk.END)
        update_task_list()
        save_tasks()
    else:
        messagebox.showwarning("Input Error", "Please enter a health task!")

def toggle_complete():
    selected = listbox.curselection()
    if selected:
        i = selected[0]
        task_text, done = tasks[i]
        tasks[i] = (task_text, not done)
        update_task_list()
        save_tasks()

def delete_task():
    selected = listbox.curselection()
    if selected:
        i = selected[0]
        del tasks[i]
        update_task_list()
        save_tasks()
    else:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

def update_task_list():
    listbox.delete(0, tk.END)
    completed = 0
    for i, (task, done) in enumerate(tasks):
        status = "✅" if done else "🕒"
        display_text = f"{status} {task}"
        listbox.insert(tk.END, display_text)
        if done:
            completed += 1
    status_label.config(text=f"📋 Completed: {completed} / {len(tasks)}")

def save_tasks():
    with open(TASK_FILE, "w") as f:
        for task, done in tasks:
            f.write(f"{task}||{int(done)}\n")

def load_tasks():
    if os.path.exists(TASK_FILE) and os.path.getsize(TASK_FILE) > 0:
        with open(TASK_FILE, "r") as f:
            for line in f:
                if "||" in line:
                    task, done = line.strip().split("||")
                    tasks.append((task, bool(int(done))))
    else:
        for task in default_tasks:
            tasks.append((task, False))

def check_reminders():
    now = datetime.datetime.now().strftime("%H:%M")
    for i, (task, done) in enumerate(tasks):
        if not done and "at" in task and task not in reminded_tasks:
            parts = task.lower().split("at")
            if len(parts) > 1:
                task_time = parts[1].strip().split(" ")[0]
                try:
                    task_hour, task_minute = map(int, task_time.split(":"))
                    now_hour, now_minute = map(int, now.split(":"))
                    if (now_hour, now_minute) >= (task_hour, task_minute):
                        messagebox.showinfo("⏰ Reminder", f"It's time for: {task}")
                        reminded_tasks.append(task)
                except:
                    continue

def repeat_reminder():
    check_reminders()
    window.after(60000, repeat_reminder)

# ------------------- UI SETUP -------------------
window = tk.Tk()
window.title("🧘‍♀️ Health Task Manager")
window.geometry("540x630")
window.configure(bg="#e9f5f2")

# Show motivational quote
show_motivation()

# -------- HEADER --------
tk.Label(window, text="🫀 Health Task Manager", font=("Verdana", 20, "bold"), fg="#1b4332", bg="#e9f5f2").pack(pady=(20, 10))

# -------- ENTRY --------
entry = tk.Entry(window, width=40, font=("Segoe UI", 13), relief="groove", bd=2)
entry.pack(pady=(5, 15))

# -------- BUTTON FRAME --------
button_frame = tk.Frame(window, bg="#e9f5f2")
button_frame.pack(pady=5)

def make_button(text, command, bg, icon=""):
    return tk.Button(button_frame, text=f"{icon} {text}", command=command, bg=bg, fg="#000", font=("Segoe UI", 10, "bold"),
                     relief="flat", width=16, height=2, activebackground="#d8f3dc", bd=1, cursor="hand2")

add_btn = make_button("Add Task", add_task, "#b7e4c7", "➕")
add_btn.grid(row=0, column=0, padx=5)

complete_btn = make_button("Mark Complete", toggle_complete, "#d0f4de", "✅")
complete_btn.grid(row=0, column=1, padx=5)

delete_btn = make_button("Delete Task", delete_task, "#f7cad0", "🗑️")
delete_btn.grid(row=0, column=2, padx=5)

# -------- TASK LISTBOX --------
listbox = tk.Listbox(window, width=60, height=15, font=("Segoe UI", 11), bd=2, relief="solid", activestyle='none')
listbox.pack(pady=20)

# -------- STATUS LABEL --------
status_label = tk.Label(window, text="📋 Completed: 0 / 0", font=("Segoe UI", 11, "italic"), bg="#e9f5f2", fg="#4a4e69")
status_label.pack()

# Load existing tasks and reminders
load_tasks()
update_task_list()
repeat_reminder()

# Start main loop
window.mainloop()
