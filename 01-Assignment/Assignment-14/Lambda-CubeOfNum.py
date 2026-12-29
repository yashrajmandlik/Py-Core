CubeOfNum = lambda No : No * No * No

def main ():
    No = int (input ("Enter the number : "))
    Ans = CubeOfNum(No)
    print("Cube of ",No," is : ",Ans)
    
if __name__ == "__main__":
    main()