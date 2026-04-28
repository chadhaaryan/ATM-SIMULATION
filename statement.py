from data import transactions
def show__statement(transactions):
    print("\nTransaction Statement:")
    if len(transactions) == 0:
        print("No transactions yet.")
    else:
        for t in transactions:
            print("-", t)