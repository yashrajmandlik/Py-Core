OddNum = lambda No : No % 2 == 1

def main ():
    No = int (input ("Enter the number : "))
    Ans = OddNum(No)

    if Ans == True:
        print("The Number is Odd")
    else:
        print("The Number is Even")
    
if __name__ == "__main__":
    main()