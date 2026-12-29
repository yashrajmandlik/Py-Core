Minimum = lambda No1,No2 : (No1 > No2)

def main ():
    No1 = int (input ("Enter the first number : "))
    No2 = int (input ("Enter the second number : "))

    Ans = Minimum(No1,No2)

    if Ans == True:
        print("The Minimum Number is : ",No2)
    else:
        print("The Minimum Number is : ",No1)
    
if __name__ == "__main__":
    main()