from data import balance,transactions
def deposit__money(balance,transactions):
    amount=eval(input("enter amount to deposit: ₹"))
    balance+=amount
    transactions.append(f"depost{amount}")
    print("Amount deposit succesfully")
    return balance