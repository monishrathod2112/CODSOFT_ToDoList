# ==========================================
# 🔥 Advanced To-Do List
# Developed By: Monish Rathod
# ==========================================

import tkinter as tk
from tkinter import ttk

# Main window
root = tk.Tk()
root.title("Advanced To-Do List | By Monish Rathod")
root.geometry("520x650")
root.configure(bg="#0f0f1a")

# Store all task data
tasks_data = []


# Convert priority into numeric value for sorting
def priority_value(priority):
    if priority == "High":
        return 3
    elif priority == "Medium":
        return 2
    else:
        return 1


# Refresh and display all tasks
def render_tasks():

    # Remove old task widgets
    for widget in task_frame.winfo_children():
        widget.destroy()

    # Sort tasks by priority
    sorted_tasks = sorted(
        tasks_data,
        key=lambda x: priority_value(x["priority"]),
        reverse=True
    )

    # Create UI for every task
    for task in sorted_tasks:
        create_task_ui(task)


# Create single task UI
def create_task_ui(task):

    # Task container frame
    frame = tk.Frame(
        task_frame,
        bg="#1a1a2b",
        pady=8
    )
    frame.pack(fill="x", pady=5, padx=10)

    # Checkbox variable
    var = tk.BooleanVar(value=task["done"])

    # Mark task complete/incomplete
    def toggle_task():

        task["done"] = var.get()

        if var.get():

            # Completed task style
            label.config(
                fg="gray",
                font=("Arial", 12, "overstrike")
            )

        else:

            # Normal task style
            label.config(
                fg="white",
                font=("Arial", 12)
            )

    # Delete task function
    def delete_task():
        tasks_data.remove(task)
        render_tasks()

    # Checkbox widget
    checkbox = tk.Checkbutton(
        frame,
        variable=var,
        command=toggle_task,
        bg="#1a1a2b",
        activebackground="#1a1a2b"
    )
    checkbox.pack(side="left", padx=5)

    # Task text label
    label = tk.Label(
        frame,
        text=task["text"],
        fg="white",
        bg="#1a1a2b",
        font=("Arial", 12),
        anchor="w",
        width=32
    )
    label.pack(side="left", padx=10)

    # Priority colors
    colors = {
        "High": "#ff5252",
        "Medium": "#ffb74d",
        "Low": "#4caf50"
    }

    # Priority color bar
    bar = tk.Label(
        frame,
        bg=colors[task["priority"]],
        width=2
    )
    bar.pack(side="left", fill="y", padx=5)

    # Delete button
    delete_btn = tk.Button(
        frame,
        text="❌",
        bg="#ff4d4d",
        fg="white",
        relief="flat",
        command=delete_task
    )
    delete_btn.pack(side="right", padx=5)

    # Show completed task style on startup
    if task["done"]:
        label.config(
            fg="gray",
            font=("Arial", 12, "overstrike")
        )


# Add new task
def add_task():

    # Get input values
    text = task_entry.get()
    priority = priority_box.get()

    # Ignore empty tasks
    if text == "":
        return

    # Store task data
    tasks_data.append({
        "text": text,
        "priority": priority,
        "done": False
    })

    # Clear entry box
    task_entry.delete(0, tk.END)

    # Refresh task list
    render_tasks()


# Main container
main = tk.Frame(root, bg="#0f0f1a")
main.pack(fill="both", expand=True)

# App title
title = tk.Label(
    main,
    text="🔥 Advanced To-Do List",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#0f0f1a"
)
title.pack(pady=15)

# Developer Credit
credit = tk.Label(
    main,
    text="Developed By Monish Rathod",
    font=("Arial", 10, "italic"),
    fg="#4cafef",
    bg="#0f0f1a"
)
credit.pack()

# Input section
input_frame = tk.Frame(main, bg="#0f0f1a")
input_frame.pack(pady=10)

# Task input field
task_entry = tk.Entry(
    input_frame,
    width=25,
    font=("Arial", 12),
    bg="#1e1e2f",
    fg="white",
    insertbackground="white"
)
task_entry.grid(row=0, column=0, padx=5)

# Priority dropdown
priority_box = ttk.Combobox(
    input_frame,
    values=["Low", "Medium", "High"],
    width=10
)

priority_box.set("Low")
priority_box.grid(row=0, column=1, padx=5)

# Add task button
add_btn = tk.Button(
    main,
    text="Add Task",
    command=add_task,
    bg="#4cafef",
    fg="white",
    font=("Arial", 12),
    relief="flat",
    padx=10,
    pady=5,
    cursor="hand2"
)
add_btn.pack(pady=10)

# Task display section
task_frame = tk.Frame(main, bg="#0f0f1a")
task_frame.pack(fill="both", expand=True)

# Footer
footer = tk.Label(
    root,
    text="© 2026 Monish Rathod | Python Tkinter Project",
    bg="#0f0f1a",
    fg="gray",
    font=("Arial", 9)
)
footer.pack(pady=5)

# Run application
root.mainloop()