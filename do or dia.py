

from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("To-Do List Application")
root.geometry("450x500")
root.configure(bg="lightblue")

# Add Task
def add_task():
    task = task_entry.get()

    if task.strip() == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        task_list.insert(END, task)
        task_entry.delete(0, END)

# Delete Task
def delete_task():
    try:
        selected = task_list.curselection()
        if selected:
            task_list.delete(selected)
        else:
            messagebox.showwarning("Warning", "Select a task")
    except:
        pass

# Update Task
def update_task():
    selected = task_list.curselection()

    if selected:
        new_task = task_entry.get()

        if new_task.strip() == "":
            messagebox.showwarning("Warning", "Enter new task")
        else:
            task_list.delete(selected)
            task_list.insert(selected, new_task)
            task_entry.delete(0, END)
    else:
        messagebox.showwarning("Warning", "Select a task")

# Heading
Label(root, text="TO-DO LIST",
      font=("Arial", 22, "bold"),
      bg="lightblue").pack(pady=20)

# Task Entry
task_entry = Entry(root, font=("Arial", 15), width=25)
task_entry.pack(pady=10)

# Buttons
Button(root, text="Add Task",
       font=("Arial", 12),
       bg="lightgreen",
       command=add_task).pack(pady=5)

Button(root, text="Update Task",
       font=("Arial", 12),
       bg="orange",
       command=update_task).pack(pady=5)

Button(root, text="Delete Task",
       font=("Arial", 12),
       bg="tomato",
       command=delete_task).pack(pady=5)

# Task List
Label(root, text="Your Tasks",
      font=("Arial", 16, "bold"),
      bg="lightblue").pack(pady=10)

task_list = Listbox(root,
                    font=("Arial", 14),
                    width=30,
                    height=10)

task_list.pack(pady=10)

root.mainloop()
