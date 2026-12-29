SquareOfNum = lambda No : No * No

def main ():
    No = int (input ("Enter the number : "))
    Ans = SquareOfNum(No)
    print("Square of ",No," is : ",Ans)
    
if __name__ == "__main__":
    main()