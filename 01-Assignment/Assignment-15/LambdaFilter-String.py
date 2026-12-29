StringFilter = lambda Str : len(Str) > 5

def main():

    Data = input("Enter strings separated by space: ").split()

    Ans = list(filter(StringFilter, Data))

    print("Strings having length greater than 5 : ", Ans)

if __name__ == "__main__":
    main()