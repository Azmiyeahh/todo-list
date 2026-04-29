""""
            1. add task
            2.delete task
"""

import tkinter as tk
from tkinter import filedialog
def add_task():
    task = entry.get()
    if task !="":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        print("please enter a task!")

def delete_task():
    try:
        selected_task = listbox.curselection()
        listbox.delete(selected_task)
    except:
        print("please select a task to delete")
def save_tasks():
    tasks = listbox.get(0, tk.END)
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "w") as f:
            for task in tasks:
                f.write(task + "\n")

def load_tasks():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        listbox.delete(0, tk.END)
        with open(file_path, "r") as f:
            for line in f:
                listbox.insert(tk.END, line.strip())
root=tk.Tk()
root.title("To-Do List")
root.geometry("450x650")
label=tk.Label(root,text="Keep Going, You’re Doing Great!")
label.pack(pady=10)
entry = tk.Entry(root,width=20)
entry.pack(pady=10)

#buttons
add_button=tk.Button(root,width=15, text="add task", bg="lightgreen", command=add_task)
add_button.pack(pady=5)

delete_button=tk.Button(root,width=15, text="delete task", bg="red", command=delete_task)
delete_button.pack(pady=5)

listbox=tk.Listbox(root, width=35, height=20,bg="beige")
listbox.pack(pady=10)

save_button = tk.Button(root, width=15, text="save tasks",bg="skyblue", command=save_tasks)
save_button.pack(pady=5)

load_button = tk.Button(root, width=15, text="load tasks",bg="gold",command=load_tasks)
load_button.pack(pady=5)


tk.mainloop()