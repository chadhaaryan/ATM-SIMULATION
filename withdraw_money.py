from data import balance,transactions
def withdraw__money(balance,transactions):
    amount=eval(input("enter the withdrawal amount:"))
    if amount<=balance:
        balance-=amount
        transactions.append(amount)
        print("collect your cash")
    else:
        print("insufficent balance")
    return balance