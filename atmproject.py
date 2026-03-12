import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "account_data.json"
LIMIT = 25000


def load_data():
    if not os.path.exists(FILE_NAME):
        data = {
            "pin": "1234",
            "current_balance": 50000,
            "saving_balance": 60000
        }
        with open(FILE_NAME, "w") as f:
            json.dump(data, f)
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_data():
    with open(FILE_NAME, "w") as f:
        json.dump(account_data, f)
account_data = load_data()


def check_pin():
    if pin_entry.get() == account_data["pin"]:
        pin_frame.pack_forget()
        account_frame.pack()
    else:
        messagebox.showerror("Error", "Incorrect PIN")

def select_account(acc):
    global account_type
    account_type = acc
    account_frame.pack_forget()
    menu_frame.pack()

def withdraw():
    try:
        amt = int(amount_entry.get())
        if amt > LIMIT:
            messagebox.showwarning("Limit", "Maximum limit is 25000")
            return

        if account_type == "current":
            if amt <= account_data["current_balance"]:
                account_data["current_balance"] -= amt
            else:
                messagebox.showerror("Error", "Insufficient Balance")
                return
        else:
            if amt <= account_data["saving_balance"]:
                account_data["saving_balance"] -= amt
            else:
                messagebox.showerror("Error", "Insufficient Balance")
                return

        save_data()
        messagebox.showinfo("Success", "Withdrawal Successful")

    except:
        messagebox.showerror("Error", "Enter valid amount")

def deposit():
    try:
        amt = int(amount_entry.get())
        if amt > LIMIT:
            messagebox.showwarning("Limit", "Maximum limit is 25000")
            return

        if account_type == "current":
            account_data["current_balance"] += amt
        else:
            account_data["saving_balance"] += amt

        save_data()
        messagebox.showinfo("Success", "Deposit Successful")

    except:
        messagebox.showerror("Error", "Enter valid amount")

def check_balance():
    if account_type == "current":
        bal = account_data["current_balance"]
    else:
        bal = account_data["saving_balance"]

    messagebox.showinfo("Balance", f"Available Balance: ₹{bal}")

def another_transaction():
    amount_entry.delete(0, tk.END)

def exit_atm():
    root.destroy()


root = tk.Tk()
root.title("ATM Machine")
root.geometry("360x420")

pin_frame = tk.Frame(root)
pin_frame.pack(pady=20)

tk.Label(pin_frame, text="Enter PIN", font=("Arial", 12)).pack()
pin_entry = tk.Entry(pin_frame, show="*", font=("Arial", 12))
pin_entry.pack()
tk.Button(pin_frame, text="Submit", command=check_pin).pack(pady=10)


account_frame = tk.Frame(root)

tk.Label(account_frame, text="Select Account", font=("Arial", 12)).pack()
tk.Button(account_frame, text="Current Account", width=20,
          command=lambda: select_account("current")).pack(pady=5)
tk.Button(account_frame, text="Saving Account", width=20,
          command=lambda: select_account("saving")).pack(pady=5)


menu_frame = tk.Frame(root)

tk.Label(menu_frame, text="Enter Amount", font=("Arial", 12)).pack()
amount_entry = tk.Entry(menu_frame, font=("Arial", 12))
amount_entry.pack()

tk.Button(menu_frame, text="Withdraw", width=20, command=withdraw).pack(pady=5)
tk.Button(menu_frame, text="Deposit", width=20, command=deposit).pack(pady=5)
tk.Button(menu_frame, text="Check Balance", width=20, command=check_balance).pack(pady=5)
tk.Button(menu_frame, text="Another Transaction", width=20, command=another_transaction).pack(pady=5)
tk.Button(menu_frame, text="Exit", width=20, command=exit_atm).pack(pady=5)

root.mainloop()
