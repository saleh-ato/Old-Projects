import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import sqlite3
from datetime import datetime
from reportlab.pdfgen import canvas


# Function to insert transactions into SQLite database
def insert_transaction():
    amount = float(entry_amount.get())
    description = entry_description.get(1.0, tk.END).strip()
    datetime_str = entry_datetime.get()
    datetime_obj = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")
    timestamp = datetime_obj.timestamp()
    
    conn = sqlite3.connect("bookkeeping.db")
    c = conn.cursor()
    c.execute("INSERT INTO transactions (amount, description, timestamp) VALUES (?, ?, ?)",
              (amount, description, timestamp))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Success", "Transaction has been saved.")


# Function to generate transactions report and save as PDF
def generate_report():
    conn = sqlite3.connect("bookkeeping.db")
    c = conn.cursor()
    c.execute("SELECT * FROM transactions ORDER BY timestamp DESC")
    transactions = c.fetchall()
    conn.close()
    
    filename = filedialog.asksaveasfilename(defaultextension=".pdf",
                                            filetypes=[("PDF Files", "*.pdf")])
    
    if filename:
        pdf = canvas.Canvas(filename)
        pdf.drawCentredString(300, 760, "Transactions Report")
        
        y = 700
        for transaction in transactions:
            amount = transaction[1]
            if amount < 0:
                amount_str = "-$%.2f" % abs(amount)
            else:
                amount_str = "$%.2f" % amount
            description = transaction[2]
            timestamp = datetime.fromtimestamp(transaction[3]).strftime("%Y-%m-%d %H:%M")
            print(description)
            pdf.drawString(50, y, amount_str)
            pdf.drawString(150, y, description)
            pdf.drawString(400, y, timestamp)
            
            y -= 20
        
        # Calculate total equity of your account
        conn = sqlite3.connect("bookkeeping.db")
        c = conn.cursor()
        c.execute("SELECT SUM(amount) FROM transactions")
        
        total_equity = c.fetchone()[0]
        conn.close()
        if total_equity is None:
            total_equity = 0.0
        
        # Add the equity of your account to the report
        pdf.drawString(50, y, "Equity:")
        pdf.drawString(150, y, "$%.2f" % total_equity)
        
        pdf.showPage()
        pdf.save()
        messagebox.showinfo("Success", "Report has been generated and saved as PDF.")


# Set up the GUI
root = tk.Tk()
root.title("Bookkeeping Software")

# Create and connect to SQLite database
conn = sqlite3.connect("bookkeeping.db")
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS transactions
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
              amount REAL,
              description TEXT,
              timestamp INTEGER)''')
conn.commit()
conn.close()

# Create widgets
label_amount = tk.Label(root, text="Amount:")
label_amount.grid(row=0, column=0, padx=10, pady=5)
entry_amount = tk.Entry(root)
entry_amount.grid(row=0, column=1, padx=10, pady=5)

label_description = tk.Label(root, text="Description:")
label_description.grid(row=1, column=0, padx=10, pady=5)
entry_description = tk.Text(root, height=5, width=30)
entry_description.grid(row=1, column=1, padx=10, pady=5)

label_datetime = tk.Label(root, text="Date and Time:")
label_datetime.grid(row=2, column=0, padx=10, pady=5)
entry_datetime = tk.Entry(root)
entry_datetime.insert(tk.END, datetime.now().strftime("%Y-%m-%d %H:%M"))
entry_datetime.grid(row=2, column=1, padx=10, pady=5)

button_submit = tk.Button(root, text="Submit", command=insert_transaction)
button_submit.grid(row=3, column=0, padx=10, pady=5)

button_report = tk.Button(root, text="Transactions Report", command=generate_report)
button_report.grid(row=3, column=1, padx=10, pady=5)

root.mainloop()