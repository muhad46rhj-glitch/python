import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Restaurant Management System")
root.geometry("800x600")

# Canvas for background
canvas = tk.Canvas(root, width=800, height=600)
canvas.pack(fill="both", expand=True)

try:
    bg_image = tk.PhotoImage(file="background.png")
    canvas.create_image(0, 0, image=bg_image, anchor="nw")
except:
    canvas.configure(bg="lightblue")

# Main frame
frame = ttk.Frame(canvas, padding=20)
canvas.create_window(400, 300, window=frame)

ttk.Label(
    frame,
    text="Stationery Order Management",
    font=("Arial", 20, "bold")
).grid(row=0, column=0, columnspan=4, pady=15)

# Currency
currency = tk.StringVar(value="USD")

ttk.Label(frame, text="Currency:").grid(row=1, column=0)

currency_box = ttk.Combobox(
    frame,
    textvariable=currency,
    values=["USD", "INR"],
    state="readonly"
)
currency_box.grid(row=1, column=1)

items = [
    ("Notebook", 3.50),
    ("Pen", 1.00),
    ("Pencil", 0.50),
    ("Eraser", 0.75),
    ("Marker", 1.50)
]

quantities = []
total_labels = []

# Validation using isdigit()
def validate(value):
    return value.isdigit() or value == ""

validate_cmd = root.register(validate)

# Generate rows using enumerate()
for i, (item, price) in enumerate(items):
    row = i + 3

    ttk.Label(frame, text=item).grid(
        row=row, column=0, padx=10, pady=5
    )

    ttk.Label(frame, text=f"${price:.2f}").grid(
        row=row, column=1, padx=10
    )

    quantity = tk.StringVar(value="0")
    quantities.append(quantity)

    ttk.Entry(
        frame,
        textvariable=quantity,
        width=10,
        validate="key",
        validatecommand=(validate_cmd, "%P")
    ).grid(row=row, column=2)

    total = ttk.Label(frame, text="$0.00")
    total.grid(row=row, column=3)
    total_labels.append(total)


def calculate():
    grand_total = 0

    for i, (item, price) in enumerate(items):
        value = quantities[i].get()

        if value == "":
            value = "0"

        if not value.isdigit():
            messagebox.showerror(
                "Error",
                "Please enter a valid quantity."
            )
            return

        quantity = int(value)

        # Ternary expression for currency
        converted_price = (
            price if currency.get() == "USD"
            else price * 83
        )

        total = quantity * converted_price
        grand_total += total

        symbol = "$" if currency.get() == "USD" else "₹"

        total_labels[i].config(
            text=f"{symbol}{total:.2f}"
        )

    symbol = "$" if currency.get() == "USD" else "₹"

    grand_label.config(
        text=f"Grand Total: {symbol}{grand_total:.2f}"
    )


def clear():
    for q in quantities:
        q.set("0")

    for label in total_labels:
        label.config(text="$0.00")

    grand_label.config(text="Grand Total: $0.00")


# Buttons
ttk.Button(
    frame,
    text="Calculate Total",
    command=calculate
).grid(row=9, column=1, pady=20)

ttk.Button(
    frame,
    text="Clear",
    command=clear
).grid(row=9, column=2)

grand_label = ttk.Label(
    frame,
    text="Grand Total: $0.00",
    font=("Arial", 14, "bold")
)
grand_label.grid(
    row=10,
    column=0,
    columnspan=4,
    pady=10
)

root.mainloop()
