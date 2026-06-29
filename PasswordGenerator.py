import tkinter as tk
from tkinter import messagebox
import string
import random


window = tk.Tk()
window.title("Random Password Generator")
window.geometry("450x450")
window.resizable(False, False)

# Variables
length = tk.IntVar(value=12)
letters = tk.BooleanVar(value=True)
numbers = tk.BooleanVar(value=True)
symbols = tk.BooleanVar(value=True)
exclude = tk.BooleanVar()

password_var = tk.StringVar()


def generate_password():
    chars = ""

    if letters.get():
        chars += string.ascii_letters

    if numbers.get():
        chars += string.digits

    if symbols.get():
        chars += string.punctuation

    if exclude.get():
        for ch in "O0Il":
            chars = chars.replace(ch, "")

    if chars == "":
        messagebox.showerror("Error", "Select at least one character type.")
        return

    pwd = ''.join(random.SystemRandom().choice(chars)
                  for _ in range(length.get()))

    password_var.set(pwd)

    check_strength(pwd)


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c.isalpha() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        strength.config(text="Strength: Weak", fg="red")
    elif score == 3:
        strength.config(text="Strength: Medium", fg="orange")
    else:
        strength.config(text="Strength: Strong", fg="green")


def copy_password():
    if password_var.get():
        pyperclip.copy(password_var.get())
        messagebox.showinfo("Copied", "Password copied to clipboard!")

title = tk.Label(window,
                 text="Random Password Generator",
                 font=("Arial", 18, "bold"))
title.pack(pady=10)

tk.Label(window, text="Password Length").pack()

tk.Scale(window,
         from_=4,
         to=50,
         orient="horizontal",
         variable=length).pack()

tk.Checkbutton(window,
               text="Include Letters",
               variable=letters).pack(anchor="w", padx=80)

tk.Checkbutton(window,
               text="Include Numbers",
               variable=numbers).pack(anchor="w", padx=80)

tk.Checkbutton(window,
               text="Include Symbols",
               variable=symbols).pack(anchor="w", padx=80)

tk.Checkbutton(window,
               text="Exclude Similar Characters (O,0,I,l)",
               variable=exclude).pack(anchor="w", padx=80)

tk.Button(window,
          text="Generate Password",
          command=generate_password,
          bg="green",
          fg="white",
          width=25).pack(pady=15)

entry = tk.Entry(window,
                 textvariable=password_var,
                 font=("Arial", 14),
                 justify="center",
                 width=30)

entry.pack()

strength = tk.Label(window,
                    text="Strength:",
                    font=("Arial", 12))

strength.pack(pady=10)

tk.Button(window,
          text="Copy Password",
          command=copy_password,
          bg="blue",
          fg="white",
          width=20).pack()

window.mainloop()git branch -M main
