
import tkinter as tk
from tkinter import ttk
import re


root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("450x400")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=15)
password_var = tk.StringVar()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    show="*",
    font=("Arial", 14),
    width=28
)
password_entry.pack(pady=10)

show_var = tk.BooleanVar()

def toggle_password():
    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")

show_checkbox = tk.Checkbutton(
    root,
    text="Show Password",
    variable=show_var,
    command=toggle_password
)
show_checkbox.pack()

strength_label = tk.Label(
    root,
    text="Enter a password",
    font=("Arial", 12, "bold"),
    fg="gray"
)
strength_label.pack(pady=10)

progress = ttk.Progressbar(
    root,
    length=280,
    maximum=6,
    mode="determinate"
)
progress.pack(pady=5)

suggestion_text = tk.StringVar()

suggestion_label = tk.Label(
    root,
    textvariable=suggestion_text,
    font=("Arial", 10),
    justify="left",
    wraplength=380
)
suggestion_label.pack(pady=10)


def analyze_password(*args):
    password = password_var.get()
    score = 0
    feedback = []


    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1


    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add a lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add a number.")


    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add a special character.")


    progress["value"] = score

    if not password:
        strength_label.config(
            text="Enter a password",
            fg="gray"
        )
        feedback = []

    elif score <= 2:
        strength_label.config(
            text="Weak Password",
            fg="red"
        )

    elif score <= 4:
        strength_label.config(
            text="Moderate Password",
            fg="orange"
        )

    else:
        strength_label.config(
            text="Strong Password",
            fg="green"
        )

    suggestion_text.set("\n".join(feedback))


password_var.trace_add("write", analyze_password)


root.mainloop()
