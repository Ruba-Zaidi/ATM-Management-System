from datetime import datetime

balance = 1000
pin = 1234          # Default PIN for existing account
daily_limit = 20000
history = []
transaction_count = 0

# ---------------- RECEIPT ----------------

def receipt(transaction, amount):
    print("\n----------- RECEIPT -----------")
    print("Transaction :", transaction)
    print("Amount      : ₹", amount)
    print("Balance     : ₹", balance)
    print("Date & Time :", datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))
    print("--------------------------------")


# ---------------- WITHDRAW ----------------

def withdraw():
    global balance, transaction_count

    amount = int(input("Enter amount to withdraw: "))

    confirm = input("Confirm Transaction (Y/N): ")

    if confirm.lower() != "y":
        print("Transaction Cancelled")
        return

    if amount <= 0:
        print("Invalid Amount")

    elif amount > daily_limit:
        print("Daily Withdrawal Limit Exceeded")

    elif amount > balance:
        print("Insufficient Funds")

    else:
        balance -= amount
        transaction_count += 1
        history.append("Withdraw : ₹" + str(amount))

        print("Withdrawal Successful")
        print("Remaining Balance = ₹", balance)

        receipt("Withdraw", amount)


# ---------------- DEPOSIT ----------------

def deposit():
    global balance, transaction_count

    amount = int(input("Enter amount to deposit: "))

    confirm = input("Confirm Transaction (Y/N): ")

    if confirm.lower() != "y":
        print("Transaction Cancelled")
        return

    if amount <= 0:
        print("Invalid Amount")

    else:
        balance += amount
        transaction_count += 1
        history.append("Deposit : ₹" + str(amount))

        print("Deposit Successful")
        print("Updated Balance = ₹", balance)

        receipt("Deposit", amount)


# ---------------- BALANCE ENQUIRY ----------------

def balance_enquiry():
    print("\nCurrent Balance = ₹", balance)


# ---------------- TRANSACTION HISTORY ----------------

def transaction_history():

    print("\n------ TRANSACTION HISTORY ------")

    if len(history) == 0:
        print("No Transactions Yet")

    else:
        for item in history:
            print(item)

    print("Total Transactions =", transaction_count)


# ---------------- CHANGE PIN ----------------

def change_pin():
    global pin

    old_pin = int(input("Enter Current PIN: "))

    if old_pin != pin:
        print("Incorrect Current PIN")
        return

    new_pin = input("Enter New 4-digit PIN: ")

    if len(new_pin) != 4 or not new_pin.isdigit():
        print("PIN must contain exactly 4 digits.")
        return

    confirm_pin = input("Confirm New PIN: ")

    if new_pin == confirm_pin:
        pin = int(new_pin)
        print("PIN Changed Successfully")

    else:
        print("PIN Mismatch")


# ---------------- MENU ----------------

def menu():

    while True:

        print("\n========== XYZ BANK ATM ==========")
        print("1. Withdraw")
        print("2. Deposit")
        print("3. Balance Enquiry")
        print("4. Transaction History")
        print("5. Change PIN")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            withdraw()

        elif choice == "2":
            deposit()

        elif choice == "3":
            balance_enquiry()

        elif choice == "4":
            transaction_history()

        elif choice == "5":
            change_pin()

        elif choice == "6":
            print("\nThank You For Banking With XYZ Bank.")
            print("Have a Nice Day!")
            break

        else:
            print("Invalid Choice")


# ---------------- LOGIN ----------------

def login():

    attempts = 3

    while attempts > 0:

        try:
            user_pin = int(input("Enter your 4-digit PIN: "))
        except ValueError:
            print("Please enter digits only.")
            continue

        if user_pin == pin:
            print("\nLogin Successful!")
            menu()
            return

        else:
            attempts -= 1

            if attempts > 0:
                print("Incorrect PIN")
                print("Attempts Left:", attempts)

            else:
                print("Account Blocked")


# ---------------- MAIN PROGRAM ----------------

print("***************************************")
print("        WELCOME TO XYZ BANK")
print("***************************************")

print("\n1. Existing Account")
print("2. New Account")

account = input("Select an option: ")

if account == "2":

    while True:

        new_pin = input("Create a 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            pin = int(new_pin)
            print("\nAccount Created Successfully!")
            print("Please Login.\n")
            break

        else:
            print("PIN must contain exactly 4 digits.")

    login()

elif account == "1":

    login()

else:
    print("Invalid Choice")