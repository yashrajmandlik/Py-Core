DataFilter = lambda No : No % 2 == 0

def main():

    Data = list(map(int, input("Enter numbers separated by space: ").split()))

    Ans = list(filter(DataFilter, Data))

    print("Even numbers : ", Ans)
    print("Count of even numbers : ", len(Ans))

if __name__ == "__main__":
    main()