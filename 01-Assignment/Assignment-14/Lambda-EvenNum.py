EvenNum = lambda No : No % 2 == 0

def main ():
    No = int (input ("Enter the number : "))
    Ans = EvenNum(No)

    if Ans == True:
        print("The Number is Even")
    else:
        print("The Number is Odd")
    
if __name__ == "__main__":
    main()