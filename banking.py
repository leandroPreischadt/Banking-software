import os

accounts = {}

def menu():
    is_running = True
    while is_running:
        os.system("clear")
        options_menu = ["1. Show Balance", "2. Deposit", "3. WithDraw", "4. Quit"]

        print("\n-------BANKING-------")
        print("--------MENU---------")
        for option in options_menu:
            print(option)
        print("---------------------")
        print("---------------------")
        
        try:
            options = int(input("\nenter a number between (1-4): "))
        except ValueError:
            print("You choose an invalid character")
            input("\nPress ENTER to continue...")
            continue

        if options < 1 or options > 4:
            print("Invalid option!")
            input("\nPress ENTER to continue...")
            continue

        match options:
            case 1:
                show_balance()
            case 2:
                deposit(accounts)
            case 3:
                withdraw()
            case 4:
                print("You left the bank")
                os.system("clear")
                is_running = False

def show_balance():
    os.system("clear")
    
    if not accounts:
        print("No accounts in the bank!")
        
        while True:
            name_account = input("\nPlease, register the first account: ").upper()
        
            if len(name_account) < 2 or  not all(c.isalpha() or c.isspace() for c in name_account):
                print("The name must be longer than 2 characters and not contain numbers!")
                continue
            else:
                break
        
        accounts[name_account] = 0.00
        os.system("clear")
        print("Account registered!")
        input("\nPress ENTER to go back to the menu...")
        return

    print("\nWhat account you want to see the balance?\n")
    print("Accounts:")
    for account in accounts:
        print(f"- {account}")

    search_account = input("\nAccount: ").upper()
    os.system("clear")
    
    if search_account in accounts:
        print(f"Account: {search_account}")
        print(f"Balance: ${accounts.get(search_account):.2f}")
    else:
        print("Account not found!")

    input("\nPress ENTER to go back to the menu...")

def deposit(accounts=accounts):
    os.system("clear")
    print("What account you want to deposit?\n")
    print("Accounts:")
    for account in accounts:
        print(f"- {account}")
    
    while True:
        name_account = input("\nAccount: ").upper()
        
        if name_account not in accounts:
            print("Accout not founded!")
            break
        else:
            break
    
    while name_account in accounts:
        try:
            amount = float(input("How many you want to deposit?: "))
            break
        except ValueError:
            print("The amount must be a number!")
    
    if name_account in accounts:
        accounts[name_account] += amount
        os.system("clear")
        print("Deposit complete!")
    
    
    input("\nPress ENTER to continue...")

def withdraw(accounts=accounts):
    os.system("clear")
    print("Which account do you want to withdraw from?\n")
    
    print("Accounts:")
    for account in accounts:
        print(f" -{account}")
    
    while True:
        name_account = input("\nAccount: ").upper()
        
        if name_account not in accounts:
            print("Accout not founded!")
            break
    
    while name_account in accounts:
        try:
            amount = float(input(f"How much do you want to withdraw from the account {name_account}: "))
            break
        except ValueError:
            print("The amount must be a number!")
    
    if name_account in accounts:
        accounts[name_account] -= amount
        os.system("clear")
        print("Withdraw complete!")
    
    input("\nPress ENTER to continue...")


def main():
    menu()

if __name__ == "__main__":
    main()