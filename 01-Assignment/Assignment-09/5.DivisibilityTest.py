def DivisibleBy(No):
    if (No % 3) == 0 and (No % 5) ==  0:
        return True
    else:
        return False
def main():
    Value = int(input("Enter a number : "))
    
    Ans = DivisibleBy(Value)

    if Ans == False:
        print("The number is not divisible by 3 and 5 .")
    else:
        print("The number is divisible by 3 and 5 .")

if __name__ == "__main__":
    main()