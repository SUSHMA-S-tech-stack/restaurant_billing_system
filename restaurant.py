import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- Window ----------------
root = tk.Tk()
root.title("Restaurant Billing System")
root.geometry("800x500")
root.resizable(False, False)

# ---------------- Colors (Dark Mode) ----------------
BG = "#1e1e1e"
SIDEBAR = "#252526"
CARD = "#2d2d30"
TEXT = "#ffffff"
BTN = "#0e639c"

root.configure(bg=BG)

# ---------------- Menu Data ----------------
menu = {
    "Pizza": 120, "Burger": 80, "Pasta": 100, "Sandwich": 60,
    "Coffee": 40, "Tea": 20, "French Fries": 70, "Noodles": 90,
    "Fried Rice": 110, "Ice Cream": 50, "Juice": 45
}

items = {}

# ---------------- Functions ----------------
def generate_bill():
    bill = ""
    total = 0

    for item, price in menu.items():
        qty = items[item].get()
        if qty.isdigit() and int(qty) > 0:
            cost = int(qty) * price
            bill += f"{item:15} x {qty} = ₹{cost}\n"
            total += cost

    if total == 0:
        messagebox.showwarning("Warning", "Please select at least one item")
        return

    bill += "\n---------------------------\n"
    bill += f"Total Amount : ₹{total}"

    messagebox.showinfo("Final Bill", bill)

def clear_all():
    for entry in items.values():
        entry.delete(0, tk.END)

# ---------------- Sidebar ----------------
sidebar = tk.Frame(root, bg=SIDEBAR, width=180)
sidebar.pack(side="left", fill="y")

tk.Label(sidebar, text="🍴 Restaurant",
         bg=SIDEBAR, fg=TEXT,
         font=("Segoe UI", 16, "bold")).pack(pady=20)

tk.Button(sidebar, text="Generate Bill",
          bg=BTN, fg="white",
          font=("Segoe UI", 11),
          relief="flat",
          command=generate_bill).pack(fill="x", padx=15, pady=10)

tk.Button(sidebar, text="Clear",
          bg="#444", fg="white",
          font=("Segoe UI", 11),
          relief="flat",
          command=clear_all).pack(fill="x", padx=15, pady=10)

tk.Button(sidebar, text="Exit",
          bg="#a1260d", fg="white",
          font=("Segoe UI", 11),
          relief="flat",
          command=root.destroy).pack(fill="x", padx=15, pady=10)

# ---------------- Main Area ----------------
main = tk.Frame(root, bg=BG)
main.pack(side="right", fill="both", expand=True)

tk.Label(main, text="Restaurant Billing System",
         bg=BG, fg=TEXT,
         font=("Segoe UI", 18, "bold")).pack(pady=10)

# ---------------- Scrollable Frame ----------------
canvas = tk.Canvas(main, bg=BG, highlightthickness=0)
scrollbar = ttk.Scrollbar(main, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg=CARD)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True, padx=20)
scrollbar.pack(side="right", fill="y")

# ---------------- Table Header ----------------
tk.Label(scrollable_frame, text="Item",
         bg=CARD, fg=TEXT,
         font=("Segoe UI", 12, "bold")).grid(row=0, column=0, padx=30, pady=10)

tk.Label(scrollable_frame, text="Price (₹)",
         bg=CARD, fg=TEXT,
         font=("Segoe UI", 12, "bold")).grid(row=0, column=1)

tk.Label(scrollable_frame, text="Quantity",
         bg=CARD, fg=TEXT,
         font=("Segoe UI", 12, "bold")).grid(row=0, column=2)

# ---------------- Menu Items ----------------
for i, (item, price) in enumerate(menu.items(), start=1):
    tk.Label(scrollable_frame, text=item,
             bg=CARD, fg=TEXT,
             font=("Segoe UI", 11)).grid(row=i, column=0, padx=30, pady=8, sticky="w")

    tk.Label(scrollable_frame, text=price,
             bg=CARD, fg=TEXT,
             font=("Segoe UI", 11)).grid(row=i, column=1)

    entry = ttk.Entry(scrollable_frame, width=6)
    entry.grid(row=i, column=2)
    items[item] = entry

root.mainloop()
