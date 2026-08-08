balance=5000
attempt= 3
while attempt > 0:
    pin=1234
    entered_pin=int(input("Enter your pin"))
    if pin == entered_pin:
        print("Balance")
        print("Deposit")
        print("Withdraw")
        print("Exit")
        choice=input("select an option: ")
        while choice != "":
            if choice ==("Exit"):
                print("Thnaks for visiting us")
                break
            elif choice=="Balance":
                print(f"Your Balance is: {balance}")
                break
            elif choice=="Withdraw":
                withdraw_amount=int(input("Enter amount you want to with draw"))
                balance-=withdraw_amount
                if balance>0:
                    print(f"Your Balance is: {balance}")
                    print("Thank you")
                else:
                    print("You have 0 amount in your account")
                choice_2=input("Do you still want to withdraw amount[y/n]: ")
                if choice_2 == "y":
                    choice=="Withdraw"
                else:
                    print("Thank you for visiting us")
                    break

    else:
        if attempt-1 !=0:
            print(f"You have {attempt-1} chances remaining")    
        else:
            print("-----------------------")
            print("Card Blocked")
            print("-----------------------")
    attempt-=1