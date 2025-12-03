is_valid = True
balance = 50000
correct_pin = 123
pin = int(input("Enter PIN: "))
if is_valid:
    if pin == correct_pin:
        print("1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print("Withdrawal successful!")
                print("Remaining balance:", balance)
            else:
                print("Insufficient balance.")
        else:
            if choice == 2:
                print("Current balance:", balance)
            else:
                if choice == 3:
                    print("Thank you for visiting")
                else:
                    print("Invalid option")
    else:
        print("Wrong PIN")
else:
    print("Card is not valid")
