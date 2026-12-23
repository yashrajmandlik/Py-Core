def Cube(No):
    return No * No * No

def main():
    Value = int(input("Enter a number : "))
    
    Ans = Cube(Value)
    print("The Cube of ",Value," is ",Ans)

if __name__ == "__main__":
    main()