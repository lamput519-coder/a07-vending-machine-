
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ==========================================
# SMART VENDING MACHINE
# Version 1.1
# ==========================================

# COLORS
BG = "#071426"
PANEL = "#0D2342"
CARD = "#142F55"
BLUE = "#168BFF"
WHITE = "#FFFFFF"
MUTED = "#A9BDD5"
GREEN = "#00D69A"
RED = "#FF6464"

# PRODUCTS
products = [
    {"name": "Coke", "price": 30, "emoji": "🥤"},
    {"name": "Pepsi", "price": 30, "emoji": "🥤"},
    {"name": "Sprite", "price": 30, "emoji": "🥤"},
    {"name": "Water", "price": 20, "emoji": "💧"},
    {"name": "Chips - ₹20", "price": 20, "emoji": "🍟"},
    {"name": "Chips - ₹50", "price": 50, "emoji": "🍟"},
    {"name": "Oreo Biscuit", "price": 25, "emoji": "🍪"},
    {"name": "Sandwich", "price": 60, "emoji": "🥪"},
    {"name": "Cheetos", "price": 10, "emoji": "🍿"},
    {"name": "Mango Juice", "price": 30, "emoji": "🥭"}
]

cart = {}
payment_method = "UPI"

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Smart Vending Machine")
root.configure(bg=BG)
root.geometry("1400x850")
root.minsize(1050, 700)

# IMPORTANT: Create Tk window before Tk variables
selected_payment = tk.StringVar(master=root, value="UPI")

root.attributes("-fullscreen", True)

root.bind(
    "<F11>",
    lambda event: root.attributes(
        "-fullscreen",
        not root.attributes("-fullscreen")
    )
)

root.bind(
    "<Escape>",
    lambda event: root.attributes("-fullscreen", False)
)

# ==========================================
# HELPER FUNCTION
# ==========================================

def label(parent, text, size=12, color=WHITE,
          bold=False, bg=None):

    return tk.Label(
        parent,
        text=text,
        font=(
            "Arial",
            size,
            "bold" if bold else "normal"
        ),
        bg=bg if bg else parent.cget("bg"),
        fg=color
    )


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=PANEL, height=95)
header.pack(fill="x")
header.pack_propagate(False)

title_frame = tk.Frame(header, bg=PANEL)
title_frame.pack(side="left", padx=25, pady=15)

label(
    title_frame,
    "▣ SMART VENDING MACHINE",
    24,
    WHITE,
    True,
    PANEL
).pack(anchor="w")

label(
    title_frame,
    "SMART  •  FAST  •  CONVENIENT",
    10,
    MUTED,
    False,
    PANEL
).pack(anchor="w", pady=3)

status_frame = tk.Frame(header, bg=PANEL)
status_frame.pack(side="right", padx=30)

label(
    status_frame,
    "● MACHINE ONLINE",
    12,
    GREEN,
    True,
    PANEL
).pack(anchor="e")

clock_label = label(
    status_frame,
    "",
    12,
    WHITE,
    False,
    PANEL
)
clock_label.pack(anchor="e", pady=5)


def update_clock():
    clock_label.config(
        text=datetime.now().strftime("%d-%m-%Y  |  %I:%M:%S %p")
    )
    root.after(1000, update_clock)


update_clock()

# ==========================================
# MAIN BODY
# ==========================================

main = tk.Frame(root, bg=BG)
main.pack(
    fill="both",
    expand=True,
    padx=18,
    pady=15
)

# LEFT PRODUCT SECTION

left = tk.Frame(main, bg=BG)
left.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 15)
)

label(
    left,
    "Choose Your Products",
    23,
    WHITE,
    True,
    BG
).pack(anchor="w", pady=(5, 5))

label(
    left,
    "Select your favourite snacks and drinks",
    11,
    MUTED,
    False,
    BG
).pack(anchor="w", pady=(0, 12))

product_grid = tk.Frame(left, bg=BG)
product_grid.pack(fill="both", expand=True)

# ==========================================
# CART FUNCTIONS
# ==========================================

cart_rows = None
total_label = None
count_label = None


def add_product(product):

    name = product["name"]

    if name in cart:
        cart[name]["quantity"] += 1
    else:
        cart[name] = {
            "price": product["price"],
            "quantity": 1
        }

    update_cart()


def change_quantity(name, amount):

    if name not in cart:
        return

    cart[name]["quantity"] += amount

    if cart[name]["quantity"] <= 0:
        del cart[name]

    update_cart()


def remove_product(name):

    if name in cart:
        del cart[name]

    update_cart()


def clear_cart():

    cart.clear()
    update_cart()


# ==========================================
# PRODUCT CARDS
# ==========================================

for index, product in enumerate(products):

    row = index // 5
    col = index % 5

    card = tk.Frame(
        product_grid,
        bg=CARD,
        highlightbackground="#294C72",
        highlightthickness=1
    )

    card.grid(
        row=row,
        column=col,
        padx=5,
        pady=7,
        sticky="nsew"
    )

    # Product icon
    tk.Label(
        card,
        text=product["emoji"],
        font=("Arial", 36),
        bg=CARD,
        fg=WHITE
    ).pack(pady=(12, 5))

    # Product name
    tk.Label(
        card,
        text=product["name"],
        font=("Arial", 11, "bold"),
        bg=CARD,
        fg=WHITE,
        wraplength=120
    ).pack(pady=5)

    # Price
    tk.Label(
        card,
        text=f"₹{product['price']}",
        font=("Arial", 18, "bold"),
        bg=CARD,
        fg=GREEN
    ).pack(pady=5)

    # Add button
    tk.Button(
        card,
        text="+ ADD",
        font=("Arial", 11, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground="#0069D9",
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        command=lambda p=product: add_product(p)
    ).pack(
        fill="x",
        padx=9,
        pady=(7, 13),
        ipady=7
    )

for col in range(5):
    product_grid.columnconfigure(col, weight=1)

for row in range(2):
    product_grid.rowconfigure(row, weight=1)


# ==========================================
# RIGHT CART PANEL
# ==========================================

right = tk.Frame(
    main,
    bg=PANEL,
    width=430,
    highlightbackground="#294C72",
    highlightthickness=1
)

right.pack(
    side="right",
    fill="y"
)

right.pack_propagate(False)

label(
    right,
    "🛒  YOUR CART",
    21,
    WHITE,
    True,
    PANEL
).pack(anchor="w", padx=20, pady=(20, 5))

count_label = label(
    right,
    "0 items",
    11,
    MUTED,
    False,
    PANEL
)
count_label.pack(anchor="w", padx=20)

tk.Frame(
    right,
    bg="#315071",
    height=1
).pack(fill="x", padx=15, pady=15)

# CART ITEM AREA

cart_rows = tk.Frame(right, bg=PANEL)
cart_rows.pack(
    fill="both",
    expand=True,
    padx=10
)


# ==========================================
# UPDATE CART
# ==========================================

def update_cart():

    for widget in cart_rows.winfo_children():
        widget.destroy()

    total = 0
    item_count = 0

    for name, item in cart.items():

        qty = item["quantity"]
        price = item["price"]
        subtotal = qty * price

        total += subtotal
        item_count += qty

        row = tk.Frame(
            cart_rows,
            bg=CARD,
            pady=7
        )

        row.pack(
            fill="x",
            pady=4
        )

        tk.Label(
            row,
            text=name,
            bg=CARD,
            fg=WHITE,
            font=("Arial", 10, "bold"),
            width=13,
            anchor="w"
        ).pack(side="left", padx=4)

        tk.Button(
            row,
            text="-",
            bg=BG,
            fg=WHITE,
            relief="flat",
            width=2,
            command=lambda n=name: change_quantity(n, -1)
        ).pack(side="left", padx=2)

        tk.Label(
            row,
            text=str(qty),
            bg=CARD,
            fg=WHITE,
            font=("Arial", 11, "bold"),
            width=2
        ).pack(side="left")

        tk.Button(
            row,
            text="+",
            bg=BLUE,
            fg=WHITE,
            relief="flat",
            width=2,
            command=lambda n=name: change_quantity(n, 1)
        ).pack(side="left", padx=2)

        tk.Label(
            row,
            text=f"₹{subtotal}",
            bg=CARD,
            fg=GREEN,
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=5)

        tk.Button(
            row,
            text="✕",
            bg=CARD,
            fg=RED,
            relief="flat",
            command=lambda n=name: remove_product(n)
        ).pack(side="right", padx=5)

    total_label.config(text=f"₹{total}")
    count_label.config(text=f"{item_count} items")


# ==========================================
# CLEAR CART
# ==========================================

tk.Button(
    right,
    text="CLEAR CART",
    bg=PANEL,
    fg=RED,
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2",
    command=clear_cart
).pack(anchor="e", padx=20, pady=5)

tk.Frame(
    right,
    bg="#315071",
    height=1
).pack(fill="x", padx=15, pady=10)


# ==========================================
# TOTAL AMOUNT
# ==========================================

total_frame = tk.Frame(right, bg=PANEL)
total_frame.pack(fill="x", padx=20, pady=10)

label(
    total_frame,
    "TOTAL AMOUNT",
    13,
    WHITE,
    True,
    PANEL
).pack(side="left")

total_label = label(
    total_frame,
    "₹0",
    26,
    GREEN,
    True,
    PANEL
)
total_label.pack(side="right")


# ==========================================
# PAYMENT SECTION
# ==========================================

label(
    right,
    "Select Payment Method",
    13,
    WHITE,
    True,
    PANEL
).pack(anchor="w", padx=20, pady=(20, 10))

payment_frame = tk.Frame(right, bg=PANEL)
payment_frame.pack(fill="x", padx=12)

payment_buttons = {}


def select_payment(method):

    selected_payment.set(method)

    for name, button in payment_buttons.items():

        if name == method:
            button.config(
                bg=BLUE,
                fg=WHITE
            )
        else:
            button.config(
                bg=CARD,
                fg=MUTED
            )


for method in ["UPI", "QR", "CARD", "CASH"]:

    button = tk.Button(
        payment_frame,
        text=method,
        font=("Arial", 10, "bold"),
        bg=CARD,
        fg=MUTED,
        relief="flat",
        cursor="hand2",
        command=lambda m=method: select_payment(m)
    )

    button.pack(
        side="left",
        expand=True,
        fill="x",
        padx=3,
        ipady=10
    )

    payment_buttons[method] = button

select_payment("UPI")


# ==========================================
# CHECKOUT
# ==========================================

def checkout():

    if not cart:
        messagebox.showwarning(
            "Empty Cart",
            "Please select a product first."
        )
        return

    total = sum(
        item["price"] * item["quantity"]
        for item in cart.values()
    )

    method = selected_payment.get()

    confirm = messagebox.askyesno(
        "Confirm Order",
        f"Total Amount: ₹{total}\n"
        f"Payment Method: {method}\n\n"
        "DEMO PAYMENT ONLY\n"
        "No real money will be collected.\n\n"
        "Confirm your order?"
    )

    if confirm:

        order_id = datetime.now().strftime("%Y%m%d%H%M%S")

        messagebox.showinfo(
            "Order Successful",
            f"Thank you for your purchase!\n\n"
            f"Order ID: {order_id}\n"
            f"Amount: ₹{total}\n"
            f"Payment: {method}\n\n"
            "Demo order completed successfully."
        )

        clear_cart()


tk.Button(
    right,
    text="PROCEED TO PAYMENT  →",
    font=("Arial", 13, "bold"),
    bg=BLUE,
    fg=WHITE,
    activebackground="#0069D9",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=checkout
).pack(
    fill="x",
    padx=20,
    pady=25,
    ipady=14
)


# ==========================================
# FOOTER
# ==========================================

footer = tk.Frame(
    root,
    bg=PANEL,
    height=45
)

footer.pack(
    fill="x",
    side="bottom"
)

label(
    footer,
    "HOME     |     ORDER HISTORY     |     HELP",
    10,
    MUTED,
    True,
    PANEL
).pack(pady=13)


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()
