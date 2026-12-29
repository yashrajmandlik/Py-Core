Maximum = lambda No1,No2 : (No1 > No2)

def main ():
    No1 = int (input ("Enter the first number : "))
    No2 = int (input ("Enter the second number : "))

    Ans = Maximum(No1,No2)

    if Ans == True:
        print("The Maximum Number is : ",No1)
    else:
        print("The Maximum Number is : ",No2)
    
if __name__ == "__main__":
    main()