balance = 1000.0

while True:
    print("\nATM Menu")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Current balance:", balance)
    elif choice == "2":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful. New balance:", balance)
        else:
            print("Enter a valid amount")
    elif choice == "3":
        amount = float(input("Enter withdrawal amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful. New balance:", balance)
        else:
            print("Insufficient balance or invalid amount")
    elif choice == "4":
        print("Exiting ATM. Thank you!")
        break
    else:
        print("Invalid option")
