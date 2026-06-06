from bank_account import BankAccount

def main():
    name = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: "))
    pin = input("Set PIN: ")
    acc = BankAccount(name, balance, pin)

    while True:
        print("\n--- MENU ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            print(acc)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            print(acc.deposit(amount))

        elif choice == "3":
            for attempt in range(3):
                entered_pin = input("Enter PIN: ")
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    print(acc.withdraw(amount, entered_pin))
                    break
                except PermissionError as e:
                    remaining = 2 - attempt
                    if remaining > 0:
                        print(f"{e} {remaining} attempt(s) left.")
                    else:
                        print("Too many wrong attempts. Account locked.")

        elif choice == "4":
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()