#i want to create a pro python software that I can create multiple accounts manually and give them credit and debit for each one. this program also can create invoices and calculate equity and etc for each account. create the python code. this app works with sqlite database and i can select accounts and modify them in the next time i open the program. This program works by user and gets info from user.
import sqlite3

# Create/connect to the SQLite database
conn = sqlite3.connect('accounts.db')
cur = conn.cursor()

# Create accounts table if it doesn't exist
cur.execute('''CREATE TABLE IF NOT EXISTS accounts
               (id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               credit REAL,
               debit REAL)''')

# Function to create a new account
def create_account():
    name = input("Enter account name: ")
    credit = float(input("Enter initial credit balance: "))
    debit = float(input("Enter initial debit balance: "))

    # Insert new account into database
    cur.execute("INSERT INTO accounts (name, credit, debit) VALUES (?, ?, ?)",
                (name, credit, debit))
    conn.commit()
    print("Account created successfully!")

# Function to modify existing account
def modify_account():
    account_id = int(input("Enter the account ID you want to modify: "))
    credit = float(input("Enter new credit balance: "))
    debit = float(input("Enter new debit balance: "))

    # Update account in database
    cur.execute("UPDATE accounts SET credit = ?, debit = ? WHERE id = ?",
                (credit, debit, account_id))
    conn.commit()
    print("Account modified successfully!")

# Function to create an invoice
def create_invoice():
    account_id = int(input("Enter the account ID to create an invoice for: "))
    invoice_amount = float(input("Enter invoice amount: "))

    # Retrieve current account details
    cur.execute("SELECT credit, debit FROM accounts WHERE id = ?", (account_id,))
    row = cur.fetchone()
    credit, debit = row[0], row[1]

    # Update account with invoice details
    credit -= invoice_amount
    debit += invoice_amount
    cur.execute("UPDATE accounts SET credit = ?, debit = ? WHERE id = ?",
                (credit, debit, account_id))
    conn.commit()
    print("Invoice created successfully!")

# Function to calculate equity for an account
def calculate_equity():
    account_id = int(input("Enter the account ID to calculate equity: "))

    # Retrieve current account details
    cur.execute("SELECT credit, debit FROM accounts WHERE id = ?", (account_id,))
    row = cur.fetchone()
    credit, debit = row[0], row[1]
    
    # Calculate equity
    equity = credit - debit
    print("Equity for Account ID", account_id, "is:", equity)

# Function to create a credit transaction
def create_credit_transaction():
    account_id = int(input("Enter the account ID to create a credit transaction for: "))
    credit_amount = float(input("Enter credit amount: "))
    
    # Retrieve current account credit balance
    cur.execute("SELECT credit FROM accounts WHERE id = ?", (account_id,))
    row = cur.fetchone()
    credit = row[0]
    
    # Update account with credit transaction
    credit += credit_amount
    cur.execute("UPDATE accounts SET credit = ? WHERE id = ?", (credit, account_id))
    conn.commit()
    print("Credit transaction created successfully!")

# Function to create a debit transaction
def create_debit_transaction():
    account_id = int(input("Enter the account ID to create a debit transaction for: "))
    debit_amount = float(input("Enter debit amount: "))
    
    # Retrieve current account debit balance
    cur.execute("SELECT debit FROM accounts WHERE id = ?", (account_id,))
    row = cur.fetchone()
    debit = row[0]
    
    # Update account with debit transaction
    debit += debit_amount
    cur.execute("UPDATE accounts SET debit = ? WHERE id = ?", (debit, account_id))
    conn.commit()
    print("Debit transaction created successfully!")

# Main menu
while True:
    print("1. Create Account")
    print("2. Modify Account")
    print("3. Create Invoice")
    print("4. Calculate Equity")
    print("5. Create Credit Transaction")
    print("6. Create Debit Transaction")
    print("7. Exit")
    choice = int(input("Enter your choice (1-7): "))

    if choice == 1:
        create_account()
    elif choice == 2:
        modify_account()
    elif choice == 3:
        create_invoice()
    elif choice == 4:
        calculate_equity()
    elif choice == 5:
        create_credit_transaction()
    elif choice == 6:
        create_debit_transaction()
    elif choice == 7:
        break
    else:
        print("Invalid choice! Please retry.")

# Close the database connection
conn.close()
print("Program exited successfully!")