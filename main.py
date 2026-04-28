from data import balance,transactions
from deposit_money import deposit__money
from display_balance import display__balance
from statement import show__statement
from withdraw_money import withdraw__money
while True:
    print("\n ATM menu")
    print("1.deposit_money")
    print("2.display_balance")
    print("3.statement")
    print("4.withdraw_money")
    print("5.exit")
    choice=input("enter your choice: ")
    if choice=='1':
        balance=deposit__money(balance,transactions)
    elif choice=='2':
        display__balance(balance)
    elif choice=='3':
        show__statement(transactions)
    elif choice=='4':
        balance=withdraw__money(balance,transactions)
    elif choice=='5':
        print("thank you")
        break
    else:
        print("invalid choice")