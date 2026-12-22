
balance = 50
rate = 0.056

for year in range(1, 31):
    deposit = balance
    interest = deposit * rate
    balance = deposit + interest

    print("Year:", year)
    print("Amount Deposit: $", round(deposit, 2))
    print("Interest: $", round(interest, 2))
    print("Total Balance: $", round(balance, 2))
    print("-------------------")

print("Final Total: $", round(balance, 2))
