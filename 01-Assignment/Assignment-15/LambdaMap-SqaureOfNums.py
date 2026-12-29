SquareOFNum = lambda No : No*No

def main():

    Data = list(map(int, input("Enter numbers : ").split()))

    Ans = list(map(SquareOFNum, Data))

    print("Data after Map of Square Of Nums : ", Ans)

if __name__ == "__main__":
    main()