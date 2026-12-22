balance=0
rate=0.03
for month in range(1,13):
    balance+=50
    interest=balance*rate/12
    balance+=interest
    print("Month:",month)
    print("Deposit:50$")
    print("Interest: $", round(interest,2))
    print("Total Saving: $", round(balance, 2))
    