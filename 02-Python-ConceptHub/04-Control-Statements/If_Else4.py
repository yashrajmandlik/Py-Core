Age = int(input("Enter your Age : "))

if((Age >= 0) and (Age <= 10)):
    print("Ticket is free")
elif((Age >= 11) and (Age <= 40)):
    print("Ticket price is 1000")
elif((Age >= 41) and (Age <= 65)):
    print("Ticket price is 700")
else:
    print("Ticket price is 500")