import random
import string
import tkinter as tk
from tkinter import messagebox

# Function to generate password
def generate_password():

    length = length_entry.get()

    # Check if length is valid
    if not length.isdigit():
        messagebox.showerror("Error", "Please enter a valid number")
        return

    length = int(length)

    characters = ""

    # Add selected character types
    if uppercase_var.get():
        characters += string.ascii_uppercase

    if lowercase_var.get():
        characters += string.ascii_lowercase

    if numbers_var.get():
        characters += string.digits

    if symbols_var.get():
        characters += string.punctuation

    # Check if at least one option selected
    if characters == "":
        messagebox.showerror("Error", "Please select at least one option")
        return

    # Generate password
    password = ''.join(random.choice(characters) for _ in range(length))

    # Show password
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    # Password strength
    if length <= 5:
        strength_label.config(text="Strength: Weak")

    elif length <= 10:
        strength_label.config(text="Strength: Medium")

    else:
        strength_label.config(text="Strength: Strong")


# Function to copy password
def copy_password():

    root.clipboard_clear()
    root.clipboard_append(password_entry.get())

    messagebox.showinfo("Copied", "Password copied successfully")


# Main window
root = tk.Tk()

root.title("Advanced Password Generator")
root.geometry("450x450")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="Password Generator",
    font=("Arial", 18, "bold")
)

heading.pack(pady=10)

# Length label
length_label = tk.Label(
    root,
    text="Enter Password Length:",
    font=("Arial", 12)
)

length_label.pack()

# Length entry
length_entry = tk.Entry(
    root,
    font=("Arial", 12)
)

length_entry.pack(pady=5)

# Checkbox variables
uppercase_var = tk.IntVar()
lowercase_var = tk.IntVar()
numbers_var = tk.IntVar()
symbols_var = tk.IntVar()

# Checkboxes
uppercase_check = tk.Checkbutton(
    root,
    text="Include Uppercase Letters",
    variable=uppercase_var
)

uppercase_check.pack(anchor='w', padx=40)

lowercase_check = tk.Checkbutton(
    root,
    text="Include Lowercase Letters",
    variable=lowercase_var
)

lowercase_check.pack(anchor='w', padx=40)

numbers_check = tk.Checkbutton(
    root,
    text="Include Numbers",
    variable=numbers_var
)

numbers_check.pack(anchor='w', padx=40)

symbols_check = tk.Checkbutton(
    root,
    text="Include Symbols",
    variable=symbols_var
)

symbols_check.pack(anchor='w', padx=40)

# Generate button
generate_btn = tk.Button(
    root,
    text="Generate Password",
    command=generate_password
)

generate_btn.pack(pady=15)

# Password display box
password_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35
)

password_entry.pack(pady=5)

# Strength label
strength_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold")
)

strength_label.pack(pady=5)

# Copy button
copy_btn = tk.Button(
    root,
    text="Copy Password",
    command=copy_password
)

copy_btn.pack(pady=10)

# Run app
root.mainloop()