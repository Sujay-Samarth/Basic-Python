def show_balance(balance):
    print(f"Your current balance is ${balance}")
def deposit():
    amount = float(input("Enter the amount you want to deposit: "))
    if amount < 0:
        print("invaild amount. ")
        return 0
    else:
        return amount
def withdraw(balance):
    amount = float(input("Enter the amount you want to withdraw: "))
    if amount > balance:
        print("Insufficient funds. Please try again.")
        return 0
    elif amount < 0:
        print("Invalid amount. Please enter a positive number.")
        return 0
    else:
        return amount

def main():
  
    balance=0
    is_running = True

    while is_running:
        print("\nWelcome to the Banking System")
        print("1. Show Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Please choose an option (1-4): ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance = balance+deposit()

        elif choice == '3':
            balance-=withdraw(balance)
        elif choice == '4':
            print("Thank you for using the Banking System. Goodbye!")
            print()
            is_running = False

if __name__ == "__main__":
 main()