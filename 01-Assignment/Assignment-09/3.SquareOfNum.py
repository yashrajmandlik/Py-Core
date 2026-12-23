def Square(No):
    return No * No

def main():
    Value = int(input("Enter a number : "))
    
    Ans = Square(Value)
    print("The square of ",Value," is ",Ans)

if __name__ == "__main__":
    main()