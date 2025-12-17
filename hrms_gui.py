import tkinter as tk
from tkinter import messagebox, scrolledtext
import os
import sys

from excel_loader import load_hr_data
from qa_engine import answer_question

# ---- Handle PyInstaller path ----
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

DATA_PATH = resource_path(os.path.join("data", "HR_DATA.xlsx"))

# ---- Load HR data ----
if not os.path.exists(DATA_PATH):
    raise FileNotFoundError("HR_DATA.xlsx not found in data folder")

employees = load_hr_data(DATA_PATH)


# ---- GUI ----
root = tk.Tk()
root.title("Offline HRMS QA Bot")
root.geometry("700x500")

title = tk.Label(root, text="Offline HRMS QA Bot", font=("Arial", 16, "bold"))
title.pack(pady=10)

subtitle = tk.Label(
    root,
    text="Ask multiple questions • Fully offline • No Internet",
    font=("Arial", 10)
)
subtitle.pack()

# ---- Question input ----
question_label = tk.Label(root, text="Enter your question:")
question_label.pack(pady=(15, 5))

question_entry = tk.Entry(root, width=80)
question_entry.pack(pady=5)

# ---- Answer area ----
output = scrolledtext.ScrolledText(root, width=85, height=18, state="disabled")
output.pack(pady=10)

# ---- Functions ----
def ask_question():
    q = question_entry.get().strip()
    if not q:
        messagebox.showwarning("Input required", "Please enter a question")
        return

    answer = answer_question(q, employees)

    output.config(state="normal")
    output.insert(tk.END, f"Q: {q}\n")
    output.insert(tk.END, f"A: {answer}\n\n")
    output.config(state="disabled")

    question_entry.delete(0, tk.END)

def clear_session():
    output.config(state="normal")
    output.delete("1.0", tk.END)
    output.config(state="disabled")

# ---- Buttons ----
btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

ask_btn = tk.Button(btn_frame, text="Ask", width=15, command=ask_question)
ask_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(btn_frame, text="End Session / Clear", width=20, command=clear_session)
clear_btn.grid(row=0, column=1, padx=10)

# ---- Start app ----
root.mainloop()
