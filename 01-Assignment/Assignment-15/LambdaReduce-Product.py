from functools import reduce

Product = lambda a, b : a * b

def main():

    Data = list(map(int, input("Enter numbers separated by space: ").split()))

    Ans = reduce(Product, Data)

    print("Product of all elements : ", Ans)

if __name__ == "__main__":
    main()