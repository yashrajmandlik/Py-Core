def  ChkGreater(No1,No2):
    if No1 > No2:
        return No1  
    else:
        return No2 

def main():
    Value1 = int(input("Enter 1st number : "))
    Value2 = int(input("Enter 2nd number : "))
    Ans = ChkGreater(Value1,Value2)

    print("The Greater Number is : ",Ans)

if __name__ == "__main__":
    main()