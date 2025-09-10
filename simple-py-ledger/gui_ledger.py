import datetime
import sqlite3
import tkinter as tk
from tkinter import messagebox

conn = sqlite3.connect('accounts.db')
cur = conn.cursor()

cur.execute('''CREATE TABLE IF NOT EXISTS accounts
               (id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               credit REAL,
               debit REAL,
               description TEXT,
               date TEXT)''')

def create_account():
    def submit():
        name = name_entry.get()
        credit = float(credit_entry.get())
        debit = float(debit_entry.get())
        cur.execute("INSERT INTO accounts (name, credit, debit) VALUES (?, ?, ?)",
                    (name, credit, debit))
        conn.commit()
        messagebox.showinfo("Success", "Account created successfully!")
        window.destroy()

    window = tk.Toplevel()
    window.title("Create Account")

    name_label = tk.Label(window, text="Account Name:")
    name_label.pack()
    name_entry = tk.Entry(window)
    name_entry.pack()

    credit_label = tk.Label(window, text="Initial Credit Balance:")
    credit_label.pack()
    credit_entry = tk.Entry(window)
    credit_entry.pack()

    debit_label = tk.Label(window, text="Initial Debit Balance:")
    debit_label.pack()
    debit_entry = tk.Entry(window)
    debit_entry.pack()

    submit_button = tk.Button(window, text="Submit", command=submit)
    submit_button.pack()

def modify_account():
    def submit():
        account_id = int(id_entry.get())
        credit = float(credit_entry.get())
        debit = float(debit_entry.get())
        cur.execute("UPDATE accounts SET credit = ?, debit = ? WHERE id = ?",
                    (credit, debit, account_id))
        conn.commit()
        messagebox.showinfo("Success", "Account modified successfully!")
        window.destroy()

    window = tk.Toplevel()
    window.title("Modify Account")

    id_label = tk.Label(window, text="Account ID:")
    id_label.pack()
    id_entry = tk.Entry(window)
    id_entry.pack()

    credit_label = tk.Label(window, text="New Credit Balance:")
    credit_label.pack()
    credit_entry = tk.Entry(window)
    credit_entry.pack()

    debit_label = tk.Label(window, text="New Debit Balance:")
    debit_label.pack()
    debit_entry = tk.Entry(window)
    debit_entry.pack()

    submit_button = tk.Button(window, text="Submit", command=submit)
    submit_button.pack()

def create_invoice():
    def submit():
        account_id = int(id_entry.get())
        invoice_amount = float(amount_entry.get())
        cur.execute("SELECT credit, debit FROM accounts WHERE id = ?", (account_id,))
        row = cur.fetchone()
        credit, debit = row[0], row[1]
        credit -= invoice_amount
        debit += invoice_amount
        cur.execute("UPDATE accounts SET credit = ?, debit = ? WHERE id = ?",
                    (credit, debit, account_id))
        conn.commit()
        messagebox.showinfo("Success", "Invoice created successfully!")
        window.destroy()

    window = tk.Toplevel()
    window.title("Create Invoice")

    id_label = tk.Label(window, text="Account ID:")
    id_label.pack()
    id_entry = tk.Entry(window)
    id_entry.pack()

    amount_label = tk.Label(window, text="Invoice Amount:")
    amount_label.pack()
    amount_entry = tk.Entry(window)
    amount_entry.pack()

    submit_button = tk.Button(window, text="Submit", command=submit)
    submit_button.pack()

def calculate_equity():
    def submit():
        account_id = int(id_entry.get())
        cur.execute("SELECT credit, debit FROM accounts WHERE id = ?", (account_id,))
        row = cur.fetchone()
        credit, debit = row[0], row[1]
        equity = credit - debit
        messagebox.showinfo("Equity", f"Equity for Account ID {account_id} is: {equity}")
        window.destroy()

    window = tk.Toplevel()
    window.title("Calculate Equity")

    id_label = tk.Label(window, text="Account ID:")
    id_label.pack()
    id_entry = tk.Entry(window)
    id_entry.pack()

    submit_button = tk.Button(window, text="Submit", command=submit)
    submit_button.pack()

def create_credit_transaction():
    def submit():
        account_id = int(id_entry.get())
        credit_amount = float(amount_entry.get())
        description = description_entry.get()
        date = datetime.datetime.now().strftime("%Y-%m-%d")
        cur.execute("SELECT credit FROM accounts WHERE id = ?", (account_id,))
        row = cur.fetchone()
        credit = row[0]
        credit += credit_amount
        cur.execute("UPDATE accounts SET credit = ?, description = ?, date = ? WHERE id = ?",
                    (credit, description, date, account_id))
        conn.commit()
        messagebox.showinfo("Success", "Credit transaction created successfully!")
        window.destroy()

    window = tk.Toplevel()
    window.title("Create Credit Transaction")

    id_label = tk.Label(window, text="Account ID:")
    id_label.pack()
    id_entry = tk.Entry(window)
    id_entry.pack()

    amount_label = tk.Label(window, text="Credit Amount:")
    amount_label.pack()
    amount_entry = tk.Entry(window)
    amount_entry.pack()

    description_label = tk.Label(window, text="Description:")
    description_label.pack()
    description_entry = tk.Entry(window)
    description_entry.pack()

    submit_button = tk.Button(window, text="Submit", command=submit)
    submit_button.pack()

def create_debit_transaction():
    def submit():
        account_id = int(id_entry.get())
        debit_amount = float(amount_entry.get())
        cur.execute("SELECT debit FROM accounts WHERE id = ?", (account_id,))
        row = cur.fetchone()
        debit = row[0]
        debit += debit_amount
        cur.execute("UPDATE accounts SET debit = ? WHERE id = ?", (debit, account_id))
        conn.commit()
        messagebox.showinfo("Success", "Debit transaction created successfully!")
        window.destroy()

    window = tk.Toplevel()
    window.title("Create Debit Transaction")

    id_label = tk.Label(window, text="Account ID:")
    id_label.pack()
    id_entry = tk.Entry(window)
    id_entry.pack()

    amount_label = tk.Label(window, text="Debit Amount:")
    amount_label.pack()
    amount_entry = tk.Entry(window)
    amount_entry.pack()

    submit_button = tk.Button(window, text="Submit", command=submit)
    submit_button.pack()

def show_ledger():
    def submit():
        account_id = int(id_entry.get())
        cur.execute("SELECT * FROM accounts WHERE id = ?", (account_id,))
        rows = cur.fetchall()
        
        if len(rows) > 0:
            ledger_text = "Account Ledger:"
            
            for row in rows:
                ledger_text += f"ID: {row[0]}"
                ledger_text += f"Name: {row[1]}"
                ledger_text += f"Credit: {row[2]}"
                ledger_text += f"Debit: {row[3]}"
                ledger_text += f"Description: {row[4]}"
                ledger_text += f"Date: {row[5]}"
                
            messagebox.showinfo("Account Ledger", ledger_text)
        else:
            messagebox.showinfo("Error", "No account found with the given ID.")
        
        window.destroy()

    window = tk.Toplevel()
    window.title("Show Account Ledger")

    id_label = tk.Label(window, text="Account ID:")
    id_label.pack()
    id_entry = tk.Entry(window)
    id_entry.pack()

    submit_button = tk.Button(window, text="Submit", command=submit)
    submit_button.pack()

window = tk.Tk()
window.title("Account Management")

menu_label = tk.Label(window, text="Main Menu")
menu_label.pack()

create_account_button = tk.Button(window, text="1. Create Account", command=create_account)
create_account_button.pack()

modify_account_button = tk.Button(window, text="2. Modify Account", command=modify_account)
modify_account_button.pack()

create_invoice_button = tk.Button(window, text="3. Create Invoice", command=create_invoice)
create_invoice_button.pack()

calculate_equity_button = tk.Button(window, text="4. Calculate Equity", command=calculate_equity)
calculate_equity_button.pack()

create_credit_transaction_button = tk.Button(window, text="5. Create Credit Transaction", command=create_credit_transaction)
create_credit_transaction_button.pack()

create_debit_transaction_button = tk.Button(window, text="6. Create Debit Transaction", command=create_debit_transaction)
create_debit_transaction_button.pack()

show_ledger_button = tk.Button(window, text="8. Show Account Ledger", command=show_ledger)
show_ledger_button.pack()

exit_button = tk.Button(window, text="7. Exit", command=window.destroy)
exit_button.pack()

window.mainloop()

conn.close()
print("Program exited successfully!")