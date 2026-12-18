balance = 1000.0

while True:
    print("\nATM Menu")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print(f"Balance: ${balance:.2f}")
    elif choice == "2":
        amount = float(input("Deposit amount: $"))
        if amount > 0:
            balance += amount
            print(f"New balance: ${balance:.2f}")
        else:
            print("Amount must be positive.")
    elif choice == "3":
        amount = float(input("Withdrawal amount: $"))
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > balance:
            print("Insufficient funds.")
        else:
            balance -= amount
            print(f"New balance: ${balance:.2f}")
    elif choice == "4":
        print("Thank you for using the ATM.")
        break
    else:
        print("Invalid option.")