import tkinter as tk
from tkinter import ttk, messagebox

# Create main window
root = tk.Tk()
root.title("Reading Schedule Planner")
root.geometry("500x350")

# Function to open Toplevel window
def open_planner():
    planner = tk.Toplevel(root)
    planner.title("Reading Schedule")
    planner.geometry("400x300")

    ttk.Label(
        planner,
        text="Reading Schedule Planner",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    # Total pages
    ttk.Label(
        planner,
        text="Total number of pages:"
    ).pack(pady=5)

    total_entry = ttk.Entry(planner)
    total_entry.pack()

    # Pages per day
    ttk.Label(
        planner,
        text="Pages to read each day:"
    ).pack(pady=5)

    daily_entry = ttk.Entry(planner)
    daily_entry.pack()

    result_label = ttk.Label(
        planner,
        text="",
        font=("Arial", 11)
    )
    result_label.pack(pady=15)

    # Calculate reading schedule
    def calculate():
        total = total_entry.get()
        daily = daily_entry.get()

        if not total.isdigit() or not daily.isdigit():
            messagebox.showerror(
                "Invalid Input",
                "Please enter numbers only."
            )
            return

        total = int(total)
        daily = int(daily)

        if daily == 0:
            messagebox.showerror(
                "Invalid Input",
                "Pages per day cannot be zero."
            )
            return

        # Floor division and modulo
        complete_days = total // daily
        remaining_pages = total % daily

        result_label.config(
            text=f"Complete reading days: {complete_days}\n"
                 f"Remaining pages: {remaining_pages}"
        )

    ttk.Button(
        planner,
        text="Calculate",
        command=calculate
    ).pack(pady=5)


# Main window
ttk.Label(
    root,
    text="Reading Schedule Planner",
    font=("Arial", 20, "bold")
).pack(pady=40)

ttk.Button(
    root,
    text="Open Reading Planner",
    command=open_planner
).pack(pady=20)

root.mainloop()
