daily_spend_amount = float(input("Please Enter Your Daily Spend Amount: " "\n"))

if(daily_spend_amount>500):
    print("You Are Spending Too Much Money (Over Your Budget)" "\n")

elif(daily_spend_amount==500):
    print("You Are Spending The Right Amount Of Money (Complete Budget)" "\n")

elif(daily_spend_amount>400 and daily_spend_amount<500):
    print("You Are Spending A Lot Of Money (Near Complete Budget)" "\n")

elif(daily_spend_amount>200 and daily_spend_amount<=400):
    print("You Are Spending A Reasonable Amount Of Money" "\n")

else:
    print("You Are Spending Less Money" "\n")

print("Thank you for using this program")