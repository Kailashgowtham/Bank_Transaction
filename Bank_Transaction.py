from functools import reduce
def trans():
    try:
        data=input("Enter Transactions(use + for deposit , - for withdrawl): ")
        amount=list(map(float,data.split()))
        return amount
    except ValueError:
        print("Enter Valid Input")
        return []

def depo(transaction):
    return list(filter(lambda x:x>0,transaction))

def wthdrw(transaction):
    return list(filter(lambda x:x<0,transaction))

def bonus(deposit):
    return list(map(lambda x:x*1.05,deposit))

def total(transaction):
    return reduce(lambda x,y:x+y,transaction,0)


def main():
    transaction=trans()
    if not transaction:
        print("No Valid Transaction")
        return 
    deposit=depo(transaction)
    withdraw=wthdrw(transaction)
    bonus_dep=bonus(deposit)
    tot_deposit=total(bonus_dep)
    tot_withdraw=total(withdraw)
    balance=tot_deposit+tot_withdraw
    print("----Transaction Summary----")
    print("All Transactions: ",transaction)
    print("Deposits: ",deposit)
    print("Withdrawals: ",withdraw)
    print("Deposits with Bonus(5%): ",bonus_dep)
    print("Total Deposits(with bons): ",tot_deposit)
    print("Total Withdrawals: ",tot_withdraw)
    print("Total Balance: ",balance)

main()