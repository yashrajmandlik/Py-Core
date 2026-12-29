DivisibleBy5 = lambda No : No % 5 == 0

def main ():
    No = int (input ("Enter the number : "))
    Ans = DivisibleBy5(No)

    if Ans == True:
        print("The Number is Divisible By 5")
    else:
        print("The Number is Not Divisible By 5")
    
if __name__ == "__main__":
    main()