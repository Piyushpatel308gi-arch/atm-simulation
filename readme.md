# 🏧 ATM Machine Simulation (Python + Tkinter)

A fully functional **ATM simulation** built with Python and Tkinter. This desktop application allows users to authenticate with a PIN, choose between current and savings accounts, and perform basic banking operations like withdrawals, deposits, and balance inquiries—all while respecting a per‑transaction limit. Account data is stored persistently in a JSON file, so balances are saved between sessions.

---

## ✨ Features

- **PIN Authentication** – Simple 4‑digit PIN verification (default: `1234`).
- **Account Selection** – Choose between **Current Account** and **Saving Account**.
- **Withdraw & Deposit** – Perform transactions with a configurable per‑transaction limit (default ₹25,000).
- **Balance Inquiry** – Instantly check your available balance.
- **Persistent Storage** – All account data (PIN and balances) is saved in `account_data.json`.
- **User‑Friendly GUI** – Clean, intuitive interface built with Tkinter.
- **Another Transaction** – Quickly reset the amount field for a new operation.
- **Exit** – Close the application safely.

---

## 🛠️ Technologies Used

- **Python 3.7+**
- **Tkinter** – for the graphical user interface (included in standard Python distribution)
- **JSON** – for lightweight, human‑readable data storage

---

## 📦 Installation & Usage

### 1. Clone the repository
```bash
git clone https://github.com/Piyushpatel308gi-arch/atm-simulation.git
cd atm-simulation