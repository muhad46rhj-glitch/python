import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("Letter Writing Application")
root.geometry("800x600")

# -----------------------------
# Functions
# -----------------------------

def new_letter():
    text.delete("1.0", tk.END)


def open_letter():
    filename = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    if filename:
        with open(filename, "r") as file:
            content = file.read()

        text.delete("1.0", tk.END)
        text.insert("1.0", content)


def save_letter():
    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    if filename:
        content = text.get("1.0", tk.END)

        with open(filename, "w") as file:
            file.write(content)

        messagebox.showinfo(
            "Saved",
            "Letter saved successfully!"
        )


# -----------------------------
# Title
# -----------------------------

title = tk.Label(
    root,
    text="Letter Writing Application",
    font=("Arial", 24, "bold")
)
title.grid(row=0, column=0, columnspan=4, pady=15)


# -----------------------------
# Text Widget
# -----------------------------

text = tk.Text(
    root,
    width=85,
    height=25,
    font=("Arial", 12),
    wrap="word"
)
text.grid(
    row=1,
    column=0,
    columnspan=4,
    padx=20,
    pady=10
)


# -----------------------------
# Buttons
# -----------------------------

new_button = tk.Button(
    root,
    text="New Letter",
    width=15,
    command=new_letter
)
new_button.grid(row=2, column=0, pady=15)

open_button = tk.Button(
    root,
    text="Open Letter",
    width=15,
    command=open_letter
)
open_button.grid(row=2, column=1, pady=15)

save_button = tk.Button(
    root,
    text="Save Letter",
    width=15,
    command=save_letter
)
save_button.grid(row=2, column=2, pady=15)

exit_button = tk.Button(
    root,
    text="Exit",
    width=15,
    command=root.destroy
)
exit_button.grid(row=2, column=3, pady=15)


# -----------------------------
# Run Application
# -----------------------------

root.mainloop()
