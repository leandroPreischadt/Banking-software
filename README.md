# Banking-software

A small Python banking system that runs in the terminal. The program allows you to create an account, check the balance, make deposits, and make withdrawals through an interactive menu.

## Features

- Automatically create the first account when choosing the balance option
- Check the balance of an existing account
- Deposit money into an account
- Withdraw money from an account
- Exit the program

## How It Works

The script stores the accounts in a dictionary called `accounts`, where:

- the key is the account name
- the value is the available balance

Example:

```python
accounts = {
    "JOAO SILVA": 150.0
}
```

## Menu

When the program runs, the user sees these options:

1. Show Balance
2. Deposit
3. WithDraw
4. Quit

## Requirements

- Python 3.10 or higher
- A terminal that supports the `clear` command
  - It works normally on Linux and macOS
  - On Windows, it is necessary to replace it with `cls`

## How to Run

1. Save the code in a `.py` file
2. Open the terminal in the project folder
3. Run:

```bash
python your_file_name.py
```

If your system uses `python3`, use:

```bash
python3 your_file_name.py
```

## Function Structure

### `menu()`

Displays the main menu and controls navigation between options.

### `show_balance()`

Shows the balance of an existing account.  
If there are no accounts yet, the program asks the user to register the first one.

### `deposit(accounts=accounts)`

Asks for an account and a deposit amount, then adds that amount to the balance.

### `withdraw(accounts=accounts)`

Asks for an account and a withdrawal amount, then subtracts that amount from the balance.

### `main()`

Program entry function responsible for starting the menu.

## Input Validation

The program tries to avoid invalid inputs with:

- `try/except` for numeric values
- account name validation
- option checking between `1` and `4`

## Notes

- The program does not save data to a file, so the accounts are lost when the program closes.
- For the script to run correctly as the main program, the final block should be:

```python
if __name__ == "__main__":
    main()
```

## Possible Next Steps

- Save accounts in a JSON file
- Create transfers between accounts
- Allow account deletion
- Improve the withdrawal and deposit flow to handle missing accounts better

