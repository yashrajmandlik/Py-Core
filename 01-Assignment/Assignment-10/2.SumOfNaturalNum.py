def Sum (No):

    Result = 0

    for i in range (1,No+1,1):
        Result = Result + i

    return Result

def main():

    Value = int (input ("Enter  a number : "))

    Ans = Sum(Value)

    print("Sum of First Natural Number is : ",Ans)

if __name__ == "__main__":
    main()