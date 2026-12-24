def EvenNum(No):

    Result = 0

    for i in range (1,No+1,1):
        if i % 2 == 0:
            print(i)

def main():

    Value = int (input ("Enter number : "))

    EvenNum(Value)

if __name__ == "__main__":
    main()