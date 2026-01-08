amount = int(input("Enter your amount of withdrwal:"))
pin = int(input("enter your pin:"))

if amount >10000:
    print("you cannnot withdraw money morethan 10000 in one time..")
    
elif pin == 123:
    print("withdrawl sucessful")

else:
    print("please enter correct PIN")